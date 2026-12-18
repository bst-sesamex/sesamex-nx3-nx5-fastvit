# FastViT · `fastvit_ma36-a1000`

Image classification · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `fastvit_ma36`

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
| Latency (median) | **30.054 ms** (rounds: 30.018, 30.071, 30.054 ms, 20 inferences per round) |
| Equivalent rate | **33.27 FPS** |
| Probe latency | 30.009 ms |
| NPU memory | 58.9 MiB (weights 55.4 MiB, internal 3.2 MiB, I/O 0.2 MiB) |
| Stability | 167 inferences in 5.02 s, 0 failures |
| Model UID | `0xc3ac6805` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x256x256 | UINT8 | RGB888P | WHD |
| outputs | 1 tensor | | | |

## Package

Directory `model/a1000/fastvit_ma36-a1000/`, compiled from [`conversion/configs/a1000/fastvit_ma36-a1000/classify.yaml`](../../../conversion/configs/a1000/fastvit_ma36-a1000/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `fastvit_ma36.ModelGraph.bin` | 1,264 | `759f7829c0861daf04b191cc24f6b831d66e9ef9720cade1cdc301c4bf3ab494` |
| `fastvit_ma36.ModelGraph.bin.txt` | 22,574 | `fd9764d023d0bedf654a8bb777edc6299ed6413ce1b5a5578ce3f064c91f963b` |
| `fastvit_ma36.meta` | 1,554 | `3ca7ede3011fa9bacf4613a2bde65214eda738de77b9cc5ff017a57b01de8f8d` |
| `fastvit_ma36.sdag.bin` | 216,320 | `11c81f17bc5220d764fb8040a49b42a5e8d265c4d0bbfa77ab640102d8880cce` |
| `weights.bin` | 58,128,512 | `2398e6b7502b98dc8558a37d855c67e850944d3e0d2cf8ebc0422c2fc1c0a513` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 fastvit_ma36
sh tools/benchmark.sh fastvit_ma36 --chip a1000
```
