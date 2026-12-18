# FastViT · `fastvit_sa36-c1200`

Image classification · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `fastvit_sa36`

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
| Latency (median) | **15.456 ms** (rounds: 15.463, 15.447, 15.456 ms, 20 inferences per round) |
| Equivalent rate | **64.70 FPS** |
| Probe latency | 15.492 ms |
| NPU memory | 47.8 MiB (weights 43.7 MiB, internal 4.0 MiB, I/O 0.2 MiB) |
| Stability | 323 inferences in 5.01 s, 0 failures |
| Model UID | `0xc1375bcb` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x256x256 | UINT8 | RGB888P | WHD |
| outputs | 1 tensor | | | |

## Package

Directory `model/c1200/fastvit_sa36-c1200/`, compiled from [`conversion/configs/c1200/fastvit_sa36-c1200/classify.yaml`](../../../conversion/configs/c1200/fastvit_sa36-c1200/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `fastvit_sa36.ModelGraph.bin` | 1,264 | `759f7829c0861daf04b191cc24f6b831d66e9ef9720cade1cdc301c4bf3ab494` |
| `fastvit_sa36.ModelGraph.bin.txt` | 22,574 | `fd9764d023d0bedf654a8bb777edc6299ed6413ce1b5a5578ce3f064c91f963b` |
| `fastvit_sa36.meta` | 1,552 | `795e2d916d2ce4a6d1921a6f2f5b40546bb19eb81075bf4a6843c7baf7d2f5b4` |
| `fastvit_sa36.sdag.bin` | 191,232 | `e9349918e1ab36e95ab9325ab51cec2f52aebe30875c5ae2f9ea4511d3f22207` |
| `weights.bin` | 45,776,384 | `92e5b3e8fb4800e687a35465719cfc70302710d0f2f52b1719c7c52ac7b812c5` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 fastvit_sa36
sh tools/benchmark.sh fastvit_sa36 --chip c1200
```
