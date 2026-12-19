[English](./README.md) | 简体中文

# FastViT 评测说明

本文说明本仓库性能与精度数据的测试方法。

## 准备

- 板卡：NX-3000-D08-M 或 NX-5000-D16-M，已安装 libbsnnrt 0.13.0 与 PyBSNN。
- `model/<芯片>/` 下的模型包已通过 `sh tools/verify.sh --chip <芯片>` 校验。

## NPU 推理基准

2026-12-18 · libbsnnrt 0.13.0 · 固件 master-v8.0.0 · 自动选核。

| 板卡 | 系统 | 内核 | bstnpu 驱动 |
|---|---|---|---|
| NX-3000-D08-M | 2.1.0_20261117-001338_371859 | 5.10.59+2.0.0-rt52 | 0.1.5 |
| NX-5000-D16-M | V2.1.1_20261210-224245_391612 | 6.1.64-rt17 | 0.2.3 |

每个模型包使用随机输入，batch 为 1。首次预热后，在板端用单调时钟仅测量 `bsnn_run` 和 `bsnn_wait`，不计输入复制、显式内存同步及 CPU 前后处理。每轮执行 N 次并计算平均时延，取 3 轮平均时延的中位数。折算 FPS 为 1000 除以时延（毫秒）。

先独立探测两次调用的平均时延。低于 15 ms、15 至不足 80 ms、80 至不足 300 ms、300 ms 及以上分别使用 50、20、8、3 次。单包折算速率由工具使用未舍入时延计算。多包使用各段报告中的毫秒值相加。稳定性测试另行连续运行至少 5 秒，按执行状态统计调用次数。数字链接指向逐包报告。本次测试不验证精度。

| 模型 | 包数 | NX-3000-D08-M (ms / FPS) | NX-5000-D16-M (ms / FPS) |
|---|---:|---:|---:|
| `fastvit_ma36` | 1 | 30.054 / 33.27 ([1](../benchmarks/a1000/fastvit_ma36-a1000/classify.md)) | 18.885 / 52.95 ([1](../benchmarks/c1200/fastvit_ma36-c1200/classify.md)) |
| `fastvit_s12` | 1 | 10.379 / 96.35 ([1](../benchmarks/a1000/fastvit_s12-a1000/classify.md)) | 5.436 / 183.95 ([1](../benchmarks/c1200/fastvit_s12-c1200/classify.md)) |
| `fastvit_sa12` | 1 | 12.158 / 82.25 ([1](../benchmarks/a1000/fastvit_sa12-a1000/classify.md)) | 6.890 / 145.14 ([1](../benchmarks/c1200/fastvit_sa12-c1200/classify.md)) |
| `fastvit_sa24` | 1 | 18.128 / 55.16 ([1](../benchmarks/a1000/fastvit_sa24-a1000/classify.md)) | 11.175 / 89.48 ([1](../benchmarks/c1200/fastvit_sa24-c1200/classify.md)) |
| `fastvit_sa36` | 1 | 24.091 / 41.51 ([1](../benchmarks/a1000/fastvit_sa36-a1000/classify.md)) | 15.456 / 64.70 ([1](../benchmarks/c1200/fastvit_sa36-c1200/classify.md)) |
| `fastvit_t12` | 1 | 9.677 / 103.34 ([1](../benchmarks/a1000/fastvit_t12-a1000/classify.md)) | 4.883 / 204.80 ([1](../benchmarks/c1200/fastvit_t12-c1200/classify.md)) |
| `fastvit_t8` | 1 | 8.271 / 120.90 ([1](../benchmarks/a1000/fastvit_t8-a1000/classify.md)) | 3.958 / 252.62 ([1](../benchmarks/c1200/fastvit_t8-c1200/classify.md)) |

### 复测步骤

在目标板安装 g++（C++17）、libbsnnrt 和 libbsrpc 开发文件。从仓库根目录在 Bash 中执行，按板卡选择一个平台。

```bash
CHIP=c1200  # NX-5000-D16-M: c1200, NX-3000-D08-M: a1000
sh tools/bench/build.sh
sh tools/verify.sh --chip "$CHIP" fastvit_ma36
sh tools/benchmark.sh fastvit_ma36 --chip "$CHIP"
```
