English | [简体中文](./README_cn.md)

# FastViT model conversion

The packages under `model/` are compiled from the configs in `configs/` with the BSTNNX 8.3.1 toolchain (`bstnnx_run`, compiler version `8.3.1-de1720ad`). Training code is not part of this repository.

## Upstream pretrained weights

- Official checkpoints via `timm` (`fastvit_{t8,t12,s12,sa12,sa24,sa36,ma36}.apple_in1k`): https://huggingface.co/timm (upstream: https://github.com/apple/ml-fastvit)

## Steps

1. **Float model.** The float ONNX used for every released package is included under `assets/` and referenced by `model_path` in its config. The scripts below export it again from the upstream checkpoint if needed.
2. **Calibration data.** Calibration data is not included. Place the calibration data in the directory specified by `input_data_set_path` (column *Calibration input* below): images for `image_folder_data_reader`, `.npy` files for `npy_folder_data_reader`. Configs marked *random* use `random_data_reader` and need no data. For split models, the calibration data of a later part is the quantized output of the previous part on the same inputs.
3. **Compile**　Run the following commands from the repository root on a host with BSTNNX 8.3.1.

```bash
cd conversion
bstnnx_run --config configs/a1000/fastvit_ma36-a1000/classify.yaml
bstnnx_run --config configs/c1200/fastvit_ma36-c1200/classify.yaml
```

4. **Verify the output**　Test the new package in a separate directory. Keep the distributed files and checksums intact. When publishing a new version, update the packages, configs, checksum records and test reports together.

Paths in the scripts and configs are relative to `conversion/`; the export scripts expect the upstream code, checkpoints and intermediate files under `./work/`. Adjust them to your environment.

## Scripts

- [`scripts/export_fastvit_all7.py`](./scripts/export_fastvit_all7.py): Re-parameterize the seven FastViT variants and export them to 4D ONNX.

## Configs

| Platform | Package | Config | Float model (`model_path`) | Shipped | Calibration input |
|-|-|-|-|-|-|
| NX-3000-D08-M | `fastvit_ma36-a1000` | [configs/a1000/fastvit_ma36-a1000/classify.yaml](configs/a1000/fastvit_ma36-a1000/classify.yaml) | `./assets/fastvit_ma36/fastvit_ma36_npu.onnx` | yes | images `./work/model/FASTVIT_QAT/calib256` |
| NX-5000-D16-M | `fastvit_ma36-c1200` | [configs/c1200/fastvit_ma36-c1200/classify.yaml](configs/c1200/fastvit_ma36-c1200/classify.yaml) | `./assets/fastvit_ma36/fastvit_ma36_npu.onnx` | yes | images `./work/model/FASTVIT_QAT/calib256` |
| NX-3000-D08-M | `fastvit_s12-a1000` | [configs/a1000/fastvit_s12-a1000/classify.yaml](configs/a1000/fastvit_s12-a1000/classify.yaml) | `./assets/fastvit_s12/fastvit_s12_npu.onnx` | yes | images `./work/model/FASTVIT_QAT/calib256` |
| NX-5000-D16-M | `fastvit_s12-c1200` | [configs/c1200/fastvit_s12-c1200/classify.yaml](configs/c1200/fastvit_s12-c1200/classify.yaml) | `./assets/fastvit_s12/fastvit_s12_npu.onnx` | yes | images `./work/model/FASTVIT_QAT/calib256` |
| NX-3000-D08-M | `fastvit_sa12-a1000` | [configs/a1000/fastvit_sa12-a1000/classify.yaml](configs/a1000/fastvit_sa12-a1000/classify.yaml) | `./assets/fastvit_sa12/fastvit_sa12_npu.onnx` | yes | images `./work/model/FASTVIT_QAT/calib256` |
| NX-5000-D16-M | `fastvit_sa12-c1200` | [configs/c1200/fastvit_sa12-c1200/classify.yaml](configs/c1200/fastvit_sa12-c1200/classify.yaml) | `./assets/fastvit_sa12/fastvit_sa12_npu.onnx` | yes | images `./work/model/FASTVIT_QAT/calib256` |
| NX-3000-D08-M | `fastvit_sa24-a1000` | [configs/a1000/fastvit_sa24-a1000/classify.yaml](configs/a1000/fastvit_sa24-a1000/classify.yaml) | `./assets/fastvit_sa24/fastvit_sa24_npu.onnx` | yes | images `./work/model/FASTVIT_QAT/calib256` |
| NX-5000-D16-M | `fastvit_sa24-c1200` | [configs/c1200/fastvit_sa24-c1200/classify.yaml](configs/c1200/fastvit_sa24-c1200/classify.yaml) | `./assets/fastvit_sa24/fastvit_sa24_npu.onnx` | yes | images `./work/model/FASTVIT_QAT/calib256` |
| NX-3000-D08-M | `fastvit_sa36-a1000` | [configs/a1000/fastvit_sa36-a1000/classify.yaml](configs/a1000/fastvit_sa36-a1000/classify.yaml) | `./assets/fastvit_sa36/fastvit_sa36_npu.onnx` | yes | images `./work/model/FASTVIT_QAT/calib256` |
| NX-5000-D16-M | `fastvit_sa36-c1200` | [configs/c1200/fastvit_sa36-c1200/classify.yaml](configs/c1200/fastvit_sa36-c1200/classify.yaml) | `./assets/fastvit_sa36/fastvit_sa36_npu.onnx` | yes | images `./work/model/FASTVIT_QAT/calib256` |
| NX-3000-D08-M | `fastvit_t12-a1000` | [configs/a1000/fastvit_t12-a1000/classify.yaml](configs/a1000/fastvit_t12-a1000/classify.yaml) | `./assets/fastvit_t12/fastvit_t12_npu.onnx` | yes | images `./work/model/FASTVIT_QAT/calib256` |
| NX-5000-D16-M | `fastvit_t12-c1200` | [configs/c1200/fastvit_t12-c1200/classify.yaml](configs/c1200/fastvit_t12-c1200/classify.yaml) | `./assets/fastvit_t12/fastvit_t12_npu.onnx` | yes | images `./work/model/FASTVIT_QAT/calib256` |
| NX-3000-D08-M | `fastvit_t8-a1000` | [configs/a1000/fastvit_t8-a1000/classify.yaml](configs/a1000/fastvit_t8-a1000/classify.yaml) | `./assets/fastvit_t8/fastvit_t8_npu.onnx` | yes | images `./work/model/FASTVIT_QAT/calib256` |
| NX-5000-D16-M | `fastvit_t8-c1200` | [configs/c1200/fastvit_t8-c1200/classify.yaml](configs/c1200/fastvit_t8-c1200/classify.yaml) | `./assets/fastvit_t8/fastvit_t8_npu.onnx` | yes | images `./work/model/FASTVIT_QAT/calib256` |

## Input format

`Quant.inputs[].image_process_config` in each config defines the color conversion, mean and scale that the compiled model applies on the NPU. The runtimes feed the raw planar uint8 image described by the package `.meta`; they must not repeat these steps.
