# FastViT · `fastvit_t12-a1000`

Image classification · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `fastvit_t12`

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
| Latency (median) | **9.677 ms** (rounds: 9.691, 9.676, 9.677 ms, 50 inferences per round) |
| Equivalent rate | **103.34 FPS** |
| Probe latency | 9.686 ms |
| NPU memory | 27.5 MiB (weights 13.2 MiB, internal 14.1 MiB, I/O 0.2 MiB) |
| Stability | 514 inferences in 5.00 s, 0 failures |
| Model UID | `0xd0439d1c` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x256x256 | UINT8 | RGB888P | WHD |
| outputs | 1 tensor | | | |

## Package

Directory `model/a1000/fastvit_t12-a1000/`, compiled from [`conversion/configs/a1000/fastvit_t12-a1000/classify.yaml`](../../../conversion/configs/a1000/fastvit_t12-a1000/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `fastvit_t12.ModelGraph.bin` | 368 | `286a78880ed51b6a095160a945b690cdd11fe50e6e192fff0456a11ebe28b557` |
| `fastvit_t12.ModelGraph.bin.txt` | 6,291 | `bb51944a59f647171e83412f0b1634ecb41d4cd1666f673ce747f3e7807d6896` |
| `fastvit_t12.meta` | 1,552 | `8cf12671c944437e133a485fd6f973ee264624fcfc2fbc7b7c9dfad57336af65` |
| `fastvit_t12.sdag.bin` | 33,536 | `c61a59a6151a16b0d4c0e2b045202605ed090510cd62c170a54b03d9ebdcc5d6` |
| `weights.bin` | 13,827,968 | `c4fcaa70191d4b071fcf2b12ab7ead4036fff82cefbedbc7aefeb4b79b133fb1` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 fastvit_t12
sh tools/benchmark.sh fastvit_t12 --chip a1000
```
