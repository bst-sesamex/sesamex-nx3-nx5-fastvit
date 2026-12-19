English | [简体中文](./README_cn.md)

# FastViT

Supported platforms: **NX-3000-D08-M** and **NX-5000-D16-M**.

ImageNet-1k image classification with FastViT (T8, T12, S12, SA12, SA24, SA36, MA36). The models are compiled with BSTNNX 8.3.1 for both platforms. This repository provides the compiled packages, Python and C++ samples, conversion configs and test reports.

## Overview

- **Task**: Image classification
- **Paper**: https://arxiv.org/abs/2303.14189
- **Upstream**: [apple/ml-fastvit](https://github.com/apple/ml-fastvit), [timm](https://github.com/huggingface/pytorch-image-models)
- **Toolchain**: BSTNNX 8.3.1 (`8.3.1-de1720ad`)
- **Board runtime**: libbsnnrt 0.13.0
Training code is not part of this repository.

### Deployment notes

- Input: 256x256 center crop, BGR planar uint8; the NPU input stage converts BGR to RGB.
- Multi-branch MobileOne / RepMixer blocks are re-parameterized before export; the attention blocks of SA12 / SA24 / SA36 / MA36 are rewritten as 4D NCHW operations.

### Upstream pretrained weights

- Official checkpoints via `timm` (`fastvit_{t8,t12,s12,sa12,sa24,sa36,ma36}.apple_in1k`): https://huggingface.co/timm (upstream: https://github.com/apple/ml-fastvit)

## Supported models

| Model | Task | Input | Parts | NX-3000-D08-M (FPS) | NX-5000-D16-M (FPS) |
|-|-|-|-:|-:|-:|
| `fastvit_ma36` | Image classification | 1x3x256x256 | 1 | [33.27](benchmarks/a1000/fastvit_ma36-a1000/classify.md) | [52.95](benchmarks/c1200/fastvit_ma36-c1200/classify.md) |
| `fastvit_s12` | Image classification | 1x3x256x256 | 1 | [96.35](benchmarks/a1000/fastvit_s12-a1000/classify.md) | [183.95](benchmarks/c1200/fastvit_s12-c1200/classify.md) |
| `fastvit_sa12` | Image classification | 1x3x256x256 | 1 | [82.25](benchmarks/a1000/fastvit_sa12-a1000/classify.md) | [145.14](benchmarks/c1200/fastvit_sa12-c1200/classify.md) |
| `fastvit_sa24` | Image classification | 1x3x256x256 | 1 | [55.16](benchmarks/a1000/fastvit_sa24-a1000/classify.md) | [89.48](benchmarks/c1200/fastvit_sa24-c1200/classify.md) |
| `fastvit_sa36` | Image classification | 1x3x256x256 | 1 | [41.51](benchmarks/a1000/fastvit_sa36-a1000/classify.md) | [64.70](benchmarks/c1200/fastvit_sa36-c1200/classify.md) |
| `fastvit_t12` | Image classification | 1x3x256x256 | 1 | [103.34](benchmarks/a1000/fastvit_t12-a1000/classify.md) | [204.80](benchmarks/c1200/fastvit_t12-c1200/classify.md) |
| `fastvit_t8` | Image classification | 1x3x256x256 | 1 | [120.90](benchmarks/a1000/fastvit_t8-a1000/classify.md) | [252.62](benchmarks/c1200/fastvit_t8-c1200/classify.md) |

Each package runs with random inputs and batch size 1. After one warm-up, a monotonic clock on the board measures only `bsnn_run` and `bsnn_wait`. Input copies, explicit memory synchronization and CPU pre- and post-processing are excluded. Each of three rounds averages N calls. The reported latency is the median of the three round means. Equivalent FPS is 1000 divided by latency in milliseconds. Single-package rates use the unrounded latency. Split-model sums use the displayed millisecond values. Stability is measured separately. [Method](./evaluator/README.md)

## Model packages

| Platform | Model | Package directories (execution order) | Size | Config | Report |
|-|-|-|-:|-|-|
| NX-3000-D08-M | `fastvit_ma36` | `fastvit_ma36-a1000` | 55.7 MiB | [1](conversion/configs/a1000/fastvit_ma36-a1000/classify.yaml) | [1](benchmarks/a1000/fastvit_ma36-a1000/classify.md) |
| NX-5000-D16-M | `fastvit_ma36` | `fastvit_ma36-c1200` | 57.7 MiB | [1](conversion/configs/c1200/fastvit_ma36-c1200/classify.yaml) | [1](benchmarks/c1200/fastvit_ma36-c1200/classify.md) |
| NX-3000-D08-M | `fastvit_s12` | `fastvit_s12-a1000` | 15.1 MiB | [1](conversion/configs/a1000/fastvit_s12-a1000/classify.yaml) | [1](benchmarks/a1000/fastvit_s12-a1000/classify.md) |
| NX-5000-D16-M | `fastvit_s12` | `fastvit_s12-c1200` | 17.1 MiB | [1](conversion/configs/c1200/fastvit_s12-c1200/classify.yaml) | [1](benchmarks/c1200/fastvit_s12-c1200/classify.md) |
| NX-3000-D08-M | `fastvit_sa12` | `fastvit_sa12-a1000` | 17.5 MiB | [1](conversion/configs/a1000/fastvit_sa12-a1000/classify.yaml) | [1](benchmarks/a1000/fastvit_sa12-a1000/classify.md) |
| NX-5000-D16-M | `fastvit_sa12` | `fastvit_sa12-c1200` | 19.5 MiB | [1](conversion/configs/c1200/fastvit_sa12-c1200/classify.yaml) | [1](benchmarks/c1200/fastvit_sa12-c1200/classify.md) |
| NX-3000-D08-M | `fastvit_sa24` | `fastvit_sa24-a1000` | 29.7 MiB | [1](conversion/configs/a1000/fastvit_sa24-a1000/classify.yaml) | [1](benchmarks/a1000/fastvit_sa24-a1000/classify.md) |
| NX-5000-D16-M | `fastvit_sa24` | `fastvit_sa24-c1200` | 31.7 MiB | [1](conversion/configs/c1200/fastvit_sa24-c1200/classify.yaml) | [1](benchmarks/c1200/fastvit_sa24-c1200/classify.md) |
| NX-3000-D08-M | `fastvit_sa36` | `fastvit_sa36-a1000` | 41.9 MiB | [1](conversion/configs/a1000/fastvit_sa36-a1000/classify.yaml) | [1](benchmarks/a1000/fastvit_sa36-a1000/classify.md) |
| NX-5000-D16-M | `fastvit_sa36` | `fastvit_sa36-c1200` | 43.9 MiB | [1](conversion/configs/c1200/fastvit_sa36-c1200/classify.yaml) | [1](benchmarks/c1200/fastvit_sa36-c1200/classify.md) |
| NX-3000-D08-M | `fastvit_t12` | `fastvit_t12-a1000` | 13.2 MiB | [1](conversion/configs/a1000/fastvit_t12-a1000/classify.yaml) | [1](benchmarks/a1000/fastvit_t12-a1000/classify.md) |
| NX-5000-D16-M | `fastvit_t12` | `fastvit_t12-c1200` | 15.2 MiB | [1](conversion/configs/c1200/fastvit_t12-c1200/classify.yaml) | [1](benchmarks/c1200/fastvit_t12-c1200/classify.md) |
| NX-3000-D08-M | `fastvit_t8` | `fastvit_t8-a1000` | 8.5 MiB | [1](conversion/configs/a1000/fastvit_t8-a1000/classify.yaml) | [1](benchmarks/a1000/fastvit_t8-a1000/classify.md) |
| NX-5000-D16-M | `fastvit_t8` | `fastvit_t8-c1200` | 10.5 MiB | [1](conversion/configs/c1200/fastvit_t8-c1200/classify.yaml) | [1](benchmarks/c1200/fastvit_t8-c1200/classify.md) |

The model packages are stored in this repository under `model/<chip>/<package>/` and can be used on the board right after cloning. Run `sh tools/verify.sh --chip <chip> <model>` to check every file against the SHA256 in `manifest.yaml`.

## Layout

```text
.
├── README.md / README_cn.md
├── LICENSE                                # MIT
├── manifest.yaml                          # model index and per-file SHA256
├── model/<chip>/<package>/                # compiled model packages
├── conversion/                            # export scripts and compile configs
├── benchmarks/<chip>/<package>/<task>.md  # per-package test report
├── runtime/{common,cpp,python}/           # Python and C++ samples, shared headers
├── evaluator/                             # benchmark and accuracy instructions
├── test_data/                             # sample inputs and reference outputs
├── tools/                                 # zoo.py, verify / run / benchmark scripts, bsnn_bench
```

## Quick start

Requirements on the board: libbsnnrt 0.13.0 with PyBSNN, Python 3 with numpy, opencv-python and PyYAML, and g++ / CMake for the C++ sample.

Check the board installation with `python3 -c "import pybsnn"`. To install PyBSNN, obtain a wheel matching the board image, Python ABI and libbsnnrt from the corresponding SDK release. Copy it to the board. The repository does not include a wheel.

```bash
read -r -p "PyBSNN wheel path: " PYBSNN_WHEEL
sh tools/install_pybsnn.sh "$PYBSNN_WHEEL"
```

```bash
# On the board, from the repository root (use --chip a1000 on NX-3000-D08-M)
python3 tools/zoo.py list
sh tools/verify.sh --chip c1200 fastvit_ma36
sh tools/run.sh fastvit_ma36 --chip c1200
sh tools/benchmark.sh fastvit_ma36 --chip c1200

# Python sample (PyBSNN)
(cd runtime/python && python3 pybsnn_demo.py)

# C++ sample (native build on the board)
sh tools/build.sh
(cd runtime/cpp && bash run_demo.sh)
```

To compile the models yourself, see [conversion/README.md](./conversion/README.md).

## Evaluation scope

This repository provides FastViT INT8 packages produced by post-training quantization (PTQ) and on-board performance measurements. Evaluate classification accuracy on your target dataset before deployment. For accuracy-sensitive applications, consider quantization-aware training or mixed precision.

## License

The code and documentation in this repository are licensed under the MIT License, see [LICENSE](./LICENSE).

The models are derived from the third-party projects and datasets below. Use and redistribution of the compiled models must also follow their licenses:

| Component | Source | License |
|-|-|-|
| Model code and weights | [apple/ml-fastvit](https://github.com/apple/ml-fastvit) | Apple custom license (see upstream LICENSE) |
| Weights distribution | [timm `fastvit_*.apple_in1k`](https://github.com/huggingface/pytorch-image-models) | Apple custom license (see upstream LICENSE) |
| Training data | [ImageNet-1k (non-commercial research use)](https://image-net.org/download) | Non-commercial research |
