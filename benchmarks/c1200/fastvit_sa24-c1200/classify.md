# FastViT · `fastvit_sa24-c1200`

Image classification · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `fastvit_sa24`

## Test environment

| Item | Value |
|---|---|
| Board | Aura · NX-5 (C1200) |
| System | BST OS `V2.1.1_20261210-224245_391612`, kernel `6.1.64-rt17` |
| Runtime | libbsnnrt `0.13.0`, bstnpu `0.2.3`, firmware `master-v8.0.0`, auto engine |
| Tool | `tools/bench/bsnn_bench` (native C++17 build) |
| Method | Random input, batch 1. One untimed warm-up. Each of three rounds averages N synchronous `bsnn_run` + `bsnn_wait` calls. Report the median of the round means. Exclude input copies, explicit memory synchronization, CPU preprocessing and postprocessing. |
| Round length | A separate probe selects 50, 20, 8 or 3 calls per round at thresholds of 15, 80 and 300 ms. |
| Stability | Separate back-to-back run for at least 5 seconds after timing. |
| Date | 2026-12-18 |

## Results

| Item | Value |
|---|---|
| Timing status | Completed |
| Latency (median) | **11.175 ms** (rounds: 11.186, 11.172, 11.175 ms, 50 inferences per round) |
| Equivalent rate | **89.48 FPS** |
| Probe latency | 11.188 ms |
| NPU memory | 35.7 MiB (weights 31.6 MiB, internal 4.0 MiB, I/O 0.2 MiB) |
| Stability | 447 inferences in 5.01 s, 0 failures |
| Model UID | `0x0d7aa802` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x256x256 | UINT8 | RGB888P | WHD |
| outputs | 1 tensor | | | |

## Package

Directory `model/c1200/fastvit_sa24-c1200/`, compiled from [`conversion/configs/c1200/fastvit_sa24-c1200/classify.yaml`](../../../conversion/configs/c1200/fastvit_sa24-c1200/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `fastvit_sa24.ModelGraph.bin` | 896 | `468a30f05dbe25135deac082f4e8d6b6b01b286819ad5b335734a3e791dfa5e8` |
| `fastvit_sa24.ModelGraph.bin.txt` | 15,811 | `36a512e6a38d34d1f8938a03fbdb75495e14a2363e65f44f7b6c0efcf7f29810` |
| `fastvit_sa24.meta` | 1,551 | `33c8b38aa76a8f4cc567b5c9dcbe3aa1cf73221a9a2c1dc2a9565f85d0a8828a` |
| `fastvit_sa24.sdag.bin` | 131,840 | `6f3c4750727169baf45534c45581c9f46b4524498f6e168eb3ae82feaae2938d` |
| `weights.bin` | 33,089,408 | `cd213bd086c4257f9eb75853ff92a32163c7ded26fa9e8c489a88f4fcf5ac617` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 fastvit_sa24
sh tools/benchmark.sh fastvit_sa24 --chip c1200
```
