# FastViT · `fastvit_sa12-c1200`

Image classification · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `fastvit_sa12`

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
| Latency (median) | **6.890 ms** (rounds: 6.882, 6.891, 6.890 ms, 50 inferences per round) |
| Equivalent rate | **145.14 FPS** |
| Probe latency | 6.889 ms |
| NPU memory | 23.6 MiB (weights 19.5 MiB, internal 4.0 MiB, I/O 0.2 MiB) |
| Stability | 722 inferences in 5.00 s, 0 failures |
| Model UID | `0x55f79324` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x256x256 | UINT8 | RGB888P | WHD |
| outputs | 1 tensor | | | |

## Package

Directory `model/c1200/fastvit_sa12-c1200/`, compiled from [`conversion/configs/c1200/fastvit_sa12-c1200/classify.yaml`](../../../conversion/configs/c1200/fastvit_sa12-c1200/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `fastvit_sa12.ModelGraph.bin` | 528 | `95717ca683db3f54271b297274910e84502d5cbc70a1773a16a678f6ef004446` |
| `fastvit_sa12.ModelGraph.bin.txt` | 9,187 | `5413461649b10fe69eb35fa360eca7f99de328790140109d43a36197461af7fb` |
| `fastvit_sa12.meta` | 1,551 | `49329e200428bc752e549194016e19a25aba04eec0b79eb541f1ad03bc90000d` |
| `fastvit_sa12.sdag.bin` | 72,448 | `ed40ebb9b157ec380607443e41dbe8d66a412c6bb752ec1eb16bad7071325690` |
| `weights.bin` | 20,402,432 | `eb134f62df78c7fbea4af0bff7fb76a1b798fbdbadbfc84cb6330eb17e8a28c1` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 fastvit_sa12
sh tools/benchmark.sh fastvit_sa12 --chip c1200
```
