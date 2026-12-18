# FastViT · `fastvit_t12-c1200`

Image classification · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `fastvit_t12`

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
| Latency (median) | **4.883 ms** (rounds: 4.875, 4.883, 4.889 ms, 50 inferences per round) |
| Equivalent rate | **204.80 FPS** |
| Probe latency | 4.880 ms |
| NPU memory | 31.5 MiB (weights 15.2 MiB, internal 16.1 MiB, I/O 0.2 MiB) |
| Stability | 1018 inferences in 5.00 s, 0 failures |
| Model UID | `0x06ba322f` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x256x256 | UINT8 | RGB888P | WHD |
| outputs | 1 tensor | | | |

## Package

Directory `model/c1200/fastvit_t12-c1200/`, compiled from [`conversion/configs/c1200/fastvit_t12-c1200/classify.yaml`](../../../conversion/configs/c1200/fastvit_t12-c1200/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `fastvit_t12.ModelGraph.bin` | 368 | `286a78880ed51b6a095160a945b690cdd11fe50e6e192fff0456a11ebe28b557` |
| `fastvit_t12.ModelGraph.bin.txt` | 6,291 | `bb51944a59f647171e83412f0b1634ecb41d4cd1666f673ce747f3e7807d6896` |
| `fastvit_t12.meta` | 1,549 | `c9a6dc3edab64d9b8970b9468802e314c2a31c3b0cc76b98af68c76c47019d5e` |
| `fastvit_t12.sdag.bin` | 33,536 | `ef00943e78a71572bcd9fc7ebec9aa89a9ff8a44a87304ab6b650d01f2b44adf` |
| `weights.bin` | 15,928,960 | `a9bf5199b823b14300819a734dc916295bb26a6bcf42ff96e9a070b59180b046` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 fastvit_t12
sh tools/benchmark.sh fastvit_t12 --chip c1200
```
