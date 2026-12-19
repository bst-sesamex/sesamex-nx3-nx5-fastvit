[English](./README.md) | 简体中文

# FastViT

适用平台为 **NX-3000-D08-M** 和 **NX-5000-D16-M**。

FastViT ImageNet-1k 图像分类（T8 / T12 / S12 / SA12 / SA24 / SA36 / MA36）。模型由 BSTNNX 8.3.1 为这两个平台编译。本仓库提供编译后的模型包、Python 与 C++ 示例、转换配置和测试报告。

## 概述

- **任务**：图像分类
- **论文**：https://arxiv.org/abs/2303.14189
- **上游实现**：[apple/ml-fastvit](https://github.com/apple/ml-fastvit), [timm](https://github.com/huggingface/pytorch-image-models)
- **工具链**：BSTNNX 8.3.1 (`8.3.1-de1720ad`)
- **板端运行时**：libbsnnrt 0.13.0
训练代码不包含在本仓库中。

### 部署说明

- 输入：256x256 中心裁剪，BGR 平面排布 uint8，BGR→RGB 由 NPU 输入级完成。
- 导出前对 MobileOne / RepMixer 多分支结构做重参数化；SA12 / SA24 / SA36 / MA36 的注意力模块改写为 4D NCHW 运算。

### 上游预训练权重下载

- 官方预训练权重（通过 `timm` 下载 `fastvit_{t8,t12,s12,sa12,sa24,sa36,ma36}.apple_in1k`）：https://huggingface.co/timm （上游仓库：https://github.com/apple/ml-fastvit ）

## 支持的模型

| 模型 | 任务 | 输入 | 段数 | NX-3000-D08-M (FPS) | NX-5000-D16-M (FPS) |
|-|-|-|-:|-:|-:|
| `fastvit_ma36` | 图像分类 | 1x3x256x256 | 1 | [33.27](benchmarks/a1000/fastvit_ma36-a1000/classify.md) | [52.95](benchmarks/c1200/fastvit_ma36-c1200/classify.md) |
| `fastvit_s12` | 图像分类 | 1x3x256x256 | 1 | [96.35](benchmarks/a1000/fastvit_s12-a1000/classify.md) | [183.95](benchmarks/c1200/fastvit_s12-c1200/classify.md) |
| `fastvit_sa12` | 图像分类 | 1x3x256x256 | 1 | [82.25](benchmarks/a1000/fastvit_sa12-a1000/classify.md) | [145.14](benchmarks/c1200/fastvit_sa12-c1200/classify.md) |
| `fastvit_sa24` | 图像分类 | 1x3x256x256 | 1 | [55.16](benchmarks/a1000/fastvit_sa24-a1000/classify.md) | [89.48](benchmarks/c1200/fastvit_sa24-c1200/classify.md) |
| `fastvit_sa36` | 图像分类 | 1x3x256x256 | 1 | [41.51](benchmarks/a1000/fastvit_sa36-a1000/classify.md) | [64.70](benchmarks/c1200/fastvit_sa36-c1200/classify.md) |
| `fastvit_t12` | 图像分类 | 1x3x256x256 | 1 | [103.34](benchmarks/a1000/fastvit_t12-a1000/classify.md) | [204.80](benchmarks/c1200/fastvit_t12-c1200/classify.md) |
| `fastvit_t8` | 图像分类 | 1x3x256x256 | 1 | [120.90](benchmarks/a1000/fastvit_t8-a1000/classify.md) | [252.62](benchmarks/c1200/fastvit_t8-c1200/classify.md) |

每个模型包使用随机输入，batch 为 1。首次预热后，在板端用单调时钟仅测量 `bsnn_run` 和 `bsnn_wait`，不计输入复制、显式内存同步及 CPU 前后处理。每轮执行 N 次并计算平均时延，取 3 轮平均时延的中位数。折算 FPS 为 1000 除以时延（毫秒）。单包速率采用工具未舍入的时延换算，分段合计采用报告中各段的毫秒值。稳定性测试独立计数。 [测试方法](./evaluator/README_cn.md)

## 模型包

| 平台 | 模型 | 包目录（按执行顺序） | 大小 | 编译配置 | 测试报告 |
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

模型包在本仓库 `model/<芯片>/<包目录>/` 下，克隆后可直接在板端使用。执行 `sh tools/verify.sh --chip <芯片> <模型>` 按 `manifest.yaml` 校验每个文件的 SHA256。

## 目录结构

```text
.
├── README.md / README_cn.md
├── LICENSE                                # MIT 许可
├── manifest.yaml                          # 模型索引与逐文件 SHA256
├── model/<chip>/<package>/                # 编译后的模型包
├── conversion/                            # 导出脚本与编译配置
├── benchmarks/<chip>/<package>/<task>.md  # 逐包测试报告
├── runtime/{common,cpp,python}/           # Python 与 C++ 示例、公共头文件
├── evaluator/                             # 性能与精度评测说明
├── test_data/                             # 示例输入与参考输出
├── tools/                                 # zoo.py、校验 / 运行 / 测速脚本、bsnn_bench
```

## 快速开始

板端需要：libbsnnrt 0.13.0 与 PyBSNN，Python 3 及 numpy、opencv-python、PyYAML，C++ 示例需要 g++ / CMake。

在板端执行 `python3 -c "import pybsnn"` 检查依赖。若未安装，请从目标板系统镜像配套的 SDK 发布包获取匹配 Python ABI 和 libbsnnrt 的 wheel，复制到板端后执行以下命令。仓库不含 wheel。

```bash
read -r -p "PyBSNN wheel path: " PYBSNN_WHEEL
sh tools/install_pybsnn.sh "$PYBSNN_WHEEL"
```

```bash
# 板端，在仓库根目录执行（在 NX-3000-D08-M 平台上使用 --chip a1000）
python3 tools/zoo.py list
sh tools/verify.sh --chip c1200 fastvit_ma36
sh tools/run.sh fastvit_ma36 --chip c1200
sh tools/benchmark.sh fastvit_ma36 --chip c1200

# Python 示例（PyBSNN）
(cd runtime/python && python3 pybsnn_demo.py)

# C++ 示例（板端原生编译）
sh tools/build.sh
(cd runtime/cpp && bash run_demo.sh)
```

自行转换与编译模型见 [conversion/README_cn.md](./conversion/README_cn.md)。

## 评测范围

本仓库提供 FastViT 的 INT8 训练后量化（PTQ）模型包和板端性能数据。部署前，请在目标数据集上评估分类精度。对精度敏感的应用可进一步评估量化感知训练或混合精度方案。

## 许可

本仓库的代码与文档采用 MIT 许可，见 [LICENSE](./LICENSE)。

模型源自下列第三方项目与数据集，使用、再分发编译后的模型时须同时遵守其许可：

| 组件 | 来源 | 许可 |
|-|-|-|
| 模型代码与权重 | [apple/ml-fastvit](https://github.com/apple/ml-fastvit) | Apple custom license (see upstream LICENSE) |
| 权重分发 | [timm `fastvit_*.apple_in1k`](https://github.com/huggingface/pytorch-image-models) | Apple custom license (see upstream LICENSE) |
| 训练数据 | [ImageNet-1k (non-commercial research use)](https://image-net.org/download) | Non-commercial research |
