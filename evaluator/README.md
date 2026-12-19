English | [简体中文](./README_cn.md)

# FastViT evaluation

This document describes how the performance and accuracy figures of this repository are produced.

## Prerequisites

- Board: NX-3000-D08-M or NX-5000-D16-M with libbsnnrt 0.13.0 and PyBSNN.
- Model packages under `model/<chip>/` checked with `sh tools/verify.sh --chip <chip>`.

## NPU inference benchmark

2026-12-18 · libbsnnrt 0.13.0 · firmware master-v8.0.0 · automatic engine selection.

| Board | System | Kernel | bstnpu driver |
|---|---|---|---|
| NX-3000-D08-M | 2.1.0_20261117-001338_371859 | 5.10.59+2.0.0-rt52 | 0.1.5 |
| NX-5000-D16-M | V2.1.1_20261210-224245_391612 | 6.1.64-rt17 | 0.2.3 |

Each package runs with random inputs and batch size 1. After one warm-up, a monotonic clock on the board measures only `bsnn_run` and `bsnn_wait`. Input copies, explicit memory synchronization and CPU pre- and post-processing are excluded. Each of three rounds averages N calls. The reported latency is the median of the three round means. Equivalent FPS is 1000 divided by latency in milliseconds.

An independent two-call probe sets N to 50 below 15 ms, 20 from 15 to under 80 ms, 8 from 80 to under 300 ms, or 3 at 300 ms and above. Single-package rates use unrounded latency. Split estimates add the reported millisecond values. A separate stability test runs for at least five seconds and counts calls by completion status. Numbered links lead to the reports. Timing does not verify accuracy.

| Model | Packages | NX-3000-D08-M (ms / FPS) | NX-5000-D16-M (ms / FPS) |
|---|---:|---:|---:|
| `fastvit_ma36` | 1 | 30.054 / 33.27 ([1](../benchmarks/a1000/fastvit_ma36-a1000/classify.md)) | 18.885 / 52.95 ([1](../benchmarks/c1200/fastvit_ma36-c1200/classify.md)) |
| `fastvit_s12` | 1 | 10.379 / 96.35 ([1](../benchmarks/a1000/fastvit_s12-a1000/classify.md)) | 5.436 / 183.95 ([1](../benchmarks/c1200/fastvit_s12-c1200/classify.md)) |
| `fastvit_sa12` | 1 | 12.158 / 82.25 ([1](../benchmarks/a1000/fastvit_sa12-a1000/classify.md)) | 6.890 / 145.14 ([1](../benchmarks/c1200/fastvit_sa12-c1200/classify.md)) |
| `fastvit_sa24` | 1 | 18.128 / 55.16 ([1](../benchmarks/a1000/fastvit_sa24-a1000/classify.md)) | 11.175 / 89.48 ([1](../benchmarks/c1200/fastvit_sa24-c1200/classify.md)) |
| `fastvit_sa36` | 1 | 24.091 / 41.51 ([1](../benchmarks/a1000/fastvit_sa36-a1000/classify.md)) | 15.456 / 64.70 ([1](../benchmarks/c1200/fastvit_sa36-c1200/classify.md)) |
| `fastvit_t12` | 1 | 9.677 / 103.34 ([1](../benchmarks/a1000/fastvit_t12-a1000/classify.md)) | 4.883 / 204.80 ([1](../benchmarks/c1200/fastvit_t12-c1200/classify.md)) |
| `fastvit_t8` | 1 | 8.271 / 120.90 ([1](../benchmarks/a1000/fastvit_t8-a1000/classify.md)) | 3.958 / 252.62 ([1](../benchmarks/c1200/fastvit_t8-c1200/classify.md)) |

### Reproduce on the board

Install g++ with C++17 support and the libbsnnrt and libbsrpc development files on the board. Start Bash at the repository root and select the target platform.

```bash
CHIP=c1200  # NX-5000-D16-M: c1200, NX-3000-D08-M: a1000
sh tools/bench/build.sh
sh tools/verify.sh --chip "$CHIP" fastvit_ma36
sh tools/benchmark.sh fastvit_ma36 --chip "$CHIP"
```
