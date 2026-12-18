# FastViT · `fastvit_sa24-a1000`

Image classification · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `fastvit_sa24`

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
| Latency (median) | **18.128 ms** (rounds: 18.131, 18.125, 18.128 ms, 20 inferences per round) |
| Equivalent rate | **55.16 FPS** |
| Probe latency | 18.131 ms |
| NPU memory | 32.2 MiB (weights 29.6 MiB, internal 2.5 MiB, I/O 0.2 MiB) |
| Stability | 275 inferences in 5.00 s, 0 failures |
| Model UID | `0xac3d4c48` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x256x256 | UINT8 | RGB888P | WHD |
| outputs | 1 tensor | | | |

## Package

Directory `model/a1000/fastvit_sa24-a1000/`, compiled from [`conversion/configs/a1000/fastvit_sa24-a1000/classify.yaml`](../../../conversion/configs/a1000/fastvit_sa24-a1000/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `fastvit_sa24.ModelGraph.bin` | 896 | `468a30f05dbe25135deac082f4e8d6b6b01b286819ad5b335734a3e791dfa5e8` |
| `fastvit_sa24.ModelGraph.bin.txt` | 15,811 | `36a512e6a38d34d1f8938a03fbdb75495e14a2363e65f44f7b6c0efcf7f29810` |
| `fastvit_sa24.meta` | 1,554 | `ed9f458bb3b3ade6f04ffb2e5da846711ba323b286224de8f56602dfdeef7473` |
| `fastvit_sa24.sdag.bin` | 131,840 | `f78080b6bf492da0cf5a937faa46c28a4d52f57deb319622465a236c744c2b3e` |
| `weights.bin` | 30,986,112 | `2e504477f15ff5df8eaceb81835f1b2dbb51fe25880ae5cd05fdee61bc980fef` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 fastvit_sa24
sh tools/benchmark.sh fastvit_sa24 --chip a1000
```
