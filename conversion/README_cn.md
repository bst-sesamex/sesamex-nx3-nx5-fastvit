[English](./README.md) | 简体中文

# FastViT 模型转换

`model/` 下的模型包由 `configs/` 中的配置经 BSTNNX 8.3.1 工具链（`bstnnx_run`，编译器版本 `8.3.1-de1720ad`）编译得到。训练代码不包含在本仓库中。

## 上游预训练权重下载

- 官方预训练权重（通过 `timm` 下载 `fastvit_{t8,t12,s12,sa12,sa24,sa36,ma36}.apple_in1k`）：https://huggingface.co/timm （上游仓库：https://github.com/apple/ml-fastvit ）

## 步骤

1. **浮点模型**：每个发布模型包所用的浮点 ONNX 都在 `assets/` 下，配置中的 `model_path` 指向它。需要时可用下列脚本从上游权重重新导出。
2. **校准数据**：校准数据不随仓库提供，请自行准备，放到配置中 `input_data_set_path` 指定的目录（见下表“校准输入”列）：`image_folder_data_reader` 用图像，`npy_folder_data_reader` 用 `.npy` 文件。标为“随机”的配置使用 `random_data_reader`，不需要数据。分段模型的后续段，校准数据是前一段对同一批输入的量化输出。
3. **编译**　在已安装 BSTNNX 8.3.1 的主机环境中，从仓库根目录执行以下命令。

```bash
cd conversion
bstnnx_run --config configs/a1000/fastvit_ma36-a1000/classify.yaml
bstnnx_run --config configs/c1200/fastvit_ma36-c1200/classify.yaml
```

4. **验证产物**　将新生成的模型包保存在独立目录中验证，保留发布包及原始校验值。维护者发布新版本时再一起更新模型、配置、校验清单和测试报告。

脚本与配置中的路径均相对于 `conversion/`；导出脚本默认上游代码、权重与中间文件位于 `./work/`，请按实际环境调整。

## 脚本

- [`scripts/export_fastvit_all7.py`](./scripts/export_fastvit_all7.py)：对 7 个 FastViT 变体做重参数化并导出 4D ONNX。

## 编译配置

| 平台 | 包目录 | 配置 | 浮点模型（`model_path`） | 随附 | 校准输入 |
|-|-|-|-|-|-|
| NX-3000-D08-M | `fastvit_ma36-a1000` | [configs/a1000/fastvit_ma36-a1000/classify.yaml](configs/a1000/fastvit_ma36-a1000/classify.yaml) | `./assets/fastvit_ma36/fastvit_ma36_npu.onnx` | 是 | 图像 `./work/model/FASTVIT_QAT/calib256` |
| NX-5000-D16-M | `fastvit_ma36-c1200` | [configs/c1200/fastvit_ma36-c1200/classify.yaml](configs/c1200/fastvit_ma36-c1200/classify.yaml) | `./assets/fastvit_ma36/fastvit_ma36_npu.onnx` | 是 | 图像 `./work/model/FASTVIT_QAT/calib256` |
| NX-3000-D08-M | `fastvit_s12-a1000` | [configs/a1000/fastvit_s12-a1000/classify.yaml](configs/a1000/fastvit_s12-a1000/classify.yaml) | `./assets/fastvit_s12/fastvit_s12_npu.onnx` | 是 | 图像 `./work/model/FASTVIT_QAT/calib256` |
| NX-5000-D16-M | `fastvit_s12-c1200` | [configs/c1200/fastvit_s12-c1200/classify.yaml](configs/c1200/fastvit_s12-c1200/classify.yaml) | `./assets/fastvit_s12/fastvit_s12_npu.onnx` | 是 | 图像 `./work/model/FASTVIT_QAT/calib256` |
| NX-3000-D08-M | `fastvit_sa12-a1000` | [configs/a1000/fastvit_sa12-a1000/classify.yaml](configs/a1000/fastvit_sa12-a1000/classify.yaml) | `./assets/fastvit_sa12/fastvit_sa12_npu.onnx` | 是 | 图像 `./work/model/FASTVIT_QAT/calib256` |
| NX-5000-D16-M | `fastvit_sa12-c1200` | [configs/c1200/fastvit_sa12-c1200/classify.yaml](configs/c1200/fastvit_sa12-c1200/classify.yaml) | `./assets/fastvit_sa12/fastvit_sa12_npu.onnx` | 是 | 图像 `./work/model/FASTVIT_QAT/calib256` |
| NX-3000-D08-M | `fastvit_sa24-a1000` | [configs/a1000/fastvit_sa24-a1000/classify.yaml](configs/a1000/fastvit_sa24-a1000/classify.yaml) | `./assets/fastvit_sa24/fastvit_sa24_npu.onnx` | 是 | 图像 `./work/model/FASTVIT_QAT/calib256` |
| NX-5000-D16-M | `fastvit_sa24-c1200` | [configs/c1200/fastvit_sa24-c1200/classify.yaml](configs/c1200/fastvit_sa24-c1200/classify.yaml) | `./assets/fastvit_sa24/fastvit_sa24_npu.onnx` | 是 | 图像 `./work/model/FASTVIT_QAT/calib256` |
| NX-3000-D08-M | `fastvit_sa36-a1000` | [configs/a1000/fastvit_sa36-a1000/classify.yaml](configs/a1000/fastvit_sa36-a1000/classify.yaml) | `./assets/fastvit_sa36/fastvit_sa36_npu.onnx` | 是 | 图像 `./work/model/FASTVIT_QAT/calib256` |
| NX-5000-D16-M | `fastvit_sa36-c1200` | [configs/c1200/fastvit_sa36-c1200/classify.yaml](configs/c1200/fastvit_sa36-c1200/classify.yaml) | `./assets/fastvit_sa36/fastvit_sa36_npu.onnx` | 是 | 图像 `./work/model/FASTVIT_QAT/calib256` |
| NX-3000-D08-M | `fastvit_t12-a1000` | [configs/a1000/fastvit_t12-a1000/classify.yaml](configs/a1000/fastvit_t12-a1000/classify.yaml) | `./assets/fastvit_t12/fastvit_t12_npu.onnx` | 是 | 图像 `./work/model/FASTVIT_QAT/calib256` |
| NX-5000-D16-M | `fastvit_t12-c1200` | [configs/c1200/fastvit_t12-c1200/classify.yaml](configs/c1200/fastvit_t12-c1200/classify.yaml) | `./assets/fastvit_t12/fastvit_t12_npu.onnx` | 是 | 图像 `./work/model/FASTVIT_QAT/calib256` |
| NX-3000-D08-M | `fastvit_t8-a1000` | [configs/a1000/fastvit_t8-a1000/classify.yaml](configs/a1000/fastvit_t8-a1000/classify.yaml) | `./assets/fastvit_t8/fastvit_t8_npu.onnx` | 是 | 图像 `./work/model/FASTVIT_QAT/calib256` |
| NX-5000-D16-M | `fastvit_t8-c1200` | [configs/c1200/fastvit_t8-c1200/classify.yaml](configs/c1200/fastvit_t8-c1200/classify.yaml) | `./assets/fastvit_t8/fastvit_t8_npu.onnx` | 是 | 图像 `./work/model/FASTVIT_QAT/calib256` |

## 输入格式

各配置中的 `Quant.inputs[].image_process_config` 定义了编译后模型在 NPU 上执行的颜色转换、均值与缩放。运行时按包内 `.meta` 描述送入原始的平面 uint8 图像，不能重复这些步骤。
