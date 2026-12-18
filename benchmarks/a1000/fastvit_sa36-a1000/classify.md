# FastViT · `fastvit_sa36-a1000`

Image classification · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `fastvit_sa36`

## Test environment

| Item | Value |
|---|---|
| Board | Kalos · NX-3 (A1000) |
| System | BST OS `2.1.0_20261117-001338_371859`, kernel `5.10.59+2.0.0-rt52` |
| Runtime | libbsnnrt `0.13.0`, bstnpu `0.1.5`, firmware `master-v8.0.0`, auto engine |
| Tool | `tools/bench/bsnn_bench` (native C++17 build) |
| Method | Random input, batch 1. One untimed warm-up. Each of three rounds averages N synchronous `bsnn_run` + `bsnn_wait` calls. Report the median of the round means. Exclude input copies, explicit memory synchronization, CPU preprocessing and postprocessing. |
| Round length | A separate probe selects 50, 20, 8 or 3 calls per round at thresholds of 15, 80 and 300 ms. |
| Stability | Separate back-to-back run for at least 5 seconds after timing. |
| Date | 2026-12-18 |

## Results

| Item | Value |
|---|---|
| Timing status | Completed |
| Latency (median) | **24.091 ms** (rounds: 24.095, 24.090, 24.091 ms, 20 inferences per round) |
| Equivalent rate | **41.51 FPS** |
| Probe latency | 24.125 ms |
| NPU memory | 44.3 MiB (weights 41.6 MiB, internal 2.5 MiB, I/O 0.2 MiB) |
| Stability | 208 inferences in 5.02 s, 0 failures |
| Model UID | `0xd53bb1ab` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x256x256 | UINT8 | RGB888P | WHD |
| outputs | 1 tensor | | | |

## Package

Directory `model/a1000/fastvit_sa36-a1000/`, compiled from [`conversion/configs/a1000/fastvit_sa36-a1000/classify.yaml`](../../../conversion/configs/a1000/fastvit_sa36-a1000/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `fastvit_sa36.ModelGraph.bin` | 1,264 | `759f7829c0861daf04b191cc24f6b831d66e9ef9720cade1cdc301c4bf3ab494` |
| `fastvit_sa36.ModelGraph.bin.txt` | 22,574 | `fd9764d023d0bedf654a8bb777edc6299ed6413ce1b5a5578ce3f064c91f963b` |
| `fastvit_sa36.meta` | 1,554 | `03bda9f229cdf12383ec29deb5552ffea2384920ba286451e0d92a1f33cd9b5a` |
| `fastvit_sa36.sdag.bin` | 191,232 | `22a4c3b7d5543c239151c8e4b6585d5c9e8b85304580860064a361d59c9c4255` |
| `weights.bin` | 43,670,784 | `3daecd6c5e5ffd0585267142adec14191fd8a584f579fd568a2ffd6465fbb3c3` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 fastvit_sa36
sh tools/benchmark.sh fastvit_sa36 --chip a1000
```
