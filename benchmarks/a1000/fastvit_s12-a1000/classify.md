# FastViT · `fastvit_s12-a1000`

Image classification · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `fastvit_s12`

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
| Latency (median) | **10.379 ms** (rounds: 10.379, 10.382, 10.376 ms, 50 inferences per round) |
| Equivalent rate | **96.35 FPS** |
| Probe latency | 10.394 ms |
| NPU memory | 17.7 MiB (weights 15.0 MiB, internal 2.5 MiB, I/O 0.2 MiB) |
| Stability | 480 inferences in 5.01 s, 0 failures |
| Model UID | `0x27dbf1f2` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x256x256 | UINT8 | RGB888P | WHD |
| outputs | 1 tensor | | | |

## Package

Directory `model/a1000/fastvit_s12-a1000/`, compiled from [`conversion/configs/a1000/fastvit_s12-a1000/classify.yaml`](../../../conversion/configs/a1000/fastvit_s12-a1000/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `fastvit_s12.ModelGraph.bin` | 368 | `286a78880ed51b6a095160a945b690cdd11fe50e6e192fff0456a11ebe28b557` |
| `fastvit_s12.ModelGraph.bin.txt` | 6,291 | `bb51944a59f647171e83412f0b1634ecb41d4cd1666f673ce747f3e7807d6896` |
| `fastvit_s12.meta` | 1,550 | `66b35e0c380e62959bb65866c25b26938a05a203f76d986e9b2456e2d24d5d84` |
| `fastvit_s12.sdag.bin` | 33,536 | `f6c07f07f17a435e0c214afbd1f1d1c89675aecb28a9c87394d401ce1fe5ea7d` |
| `weights.bin` | 15,768,448 | `71a1f2241c0f9b0eb72fe1ca0f7a72f4f076acdb0af792ce714263d3d9954667` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 fastvit_s12
sh tools/benchmark.sh fastvit_s12 --chip a1000
```
