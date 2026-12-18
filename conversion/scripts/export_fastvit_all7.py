import glob, torch, torch.nn as nn, torch.nn.functional as F, onnx, timm
from safetensors.torch import load_file
from pathlib import Path

class Pure4DAttention(nn.Module):
    def __init__(self, orig_attn):
        super().__init__()
        self.num_heads = orig_attn.num_heads
        self.head_dim = orig_attn.head_dim
        self.scale = orig_attn.scale
        dim = self.num_heads * self.head_dim
        self.qkv = nn.Conv2d(dim, dim * 3, 1, bias=(orig_attn.qkv.bias is not None))
        with torch.no_grad():
            self.qkv.weight.copy_(orig_attn.qkv.weight.view(dim * 3, dim, 1, 1))
            if orig_attn.qkv.bias is not None:
                self.qkv.bias.copy_(orig_attn.qkv.bias)
        self.proj = nn.Conv2d(dim, dim, 1, bias=(orig_attn.proj.bias is not None))
        with torch.no_grad():
            self.proj.weight.copy_(orig_attn.proj.weight.view(dim, dim, 1, 1))
            if orig_attn.proj.bias is not None:
                self.proj.bias.copy_(orig_attn.proj.bias)

    def forward(self, x):
        B, C, H, W = x.shape
        N = H * W
        qkv = self.qkv(x)
        q, k, v = torch.split(qkv, C, dim=1)
        q = q.reshape(B, self.num_heads, self.head_dim, N).transpose(2, 3)
        k = k.reshape(B, self.num_heads, self.head_dim, N)
        v = v.reshape(B, self.num_heads, self.head_dim, N).transpose(2, 3)
        attn = F.softmax(torch.matmul(q * self.scale, k), dim=-1)
        out = torch.matmul(attn, v).transpose(2, 3).reshape(B, C, H, W)
        return self.proj(out)

def patch_4d_attention(model):
    cnt = 0
    for name, child in list(model.named_children()):
        if child.__class__.__name__ == "Attention" and hasattr(child, "qkv") and hasattr(child, "proj"):
            setattr(model, name, Pure4DAttention(child))
            cnt += 1
        else:
            cnt += patch_4d_attention(child)
    return cnt

class ExportWrapper(nn.Module):
    def __init__(self, core):
        super().__init__()
        self.core = core
        self.register_buffer("mean", torch.tensor([0.485, 0.456, 0.406]).view(1, 3, 1, 1))
        self.register_buffer("std", torch.tensor([0.229, 0.224, 0.225]).view(1, 3, 1, 1))
    def forward(self, images):
        return self.core((images - self.mean) / self.std)

variants = ["fastvit_t8", "fastvit_t12", "fastvit_s12", "fastvit_sa12", "fastvit_sa24", "fastvit_sa36", "fastvit_ma36"]
for var in variants:
    out_dir = Path(f"./work/model/FASTVIT_QAT/{var}")
    out_dir.mkdir(parents=True, exist_ok=True)
    onnx_p = str(out_dir / f"{var}_npu.onnx")
    m = timm.create_model(var, pretrained=False).eval()
    st_files = glob.glob(f"./work/pretrained/25_fastvit/{var}.apple_in1k/*.safetensors")
    pt_files = glob.glob(f"./work/pretrained/25_fastvit/{var}.apple_in1k/*.bin") + glob.glob(f"./work/pretrained/25_fastvit/{var}.apple_in1k/*.pth")
    loaded = "none"
    if st_files:
        m.load_state_dict(load_file(st_files[0]), strict=False)
        loaded = Path(st_files[0]).name
    elif pt_files:
        m.load_state_dict(torch.load(pt_files[0], map_location="cpu"), strict=False)
        loaded = Path(pt_files[0]).name
    try:
        from timm.utils.model import reparameterize_model
        m = reparameterize_model(m)
    except Exception:
        for mod in m.modules():
            if hasattr(mod, "reparameterize"):
                mod.reparameterize()
    n_attn = patch_4d_attention(m)
    wrapper = ExportWrapper(m).eval()
    torch.onnx.export(wrapper, torch.randn(1, 3, 256, 256), onnx_p, input_names=["images"], output_names=["logits"], opset_version=17, do_constant_folding=True)
    om = onnx.load(onnx_p)
    onnx.checker.check_model(om)
    m_inf = onnx.shape_inference.infer_shapes(om)
    hi = [vi.name for vi in list(m_inf.graph.value_info) + list(m_inf.graph.output) if len(vi.type.tensor_type.shape.dim) > 4]
    print(f"Exported {var} (wt={loaded}): 4D_attn={n_attn}, >4D={len(hi)}, size={Path(onnx_p).stat().st_size/1e6:.1f}MB", flush=True)
