# FastViT · `fastvit_t8-c1200`

Image classification · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `fastvit_t8`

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
| Latency (median) | **3.958 ms** (rounds: 3.967, 3.958, 3.950 ms, 50 inferences per round) |
| Equivalent rate | **252.62 FPS** |
| Probe latency | 3.986 ms |
| NPU memory | 24.6 MiB (weights 10.5 MiB, internal 13.9 MiB, I/O 0.2 MiB) |
| Stability | 1256 inferences in 5.00 s, 0 failures |
| Model UID | `0x4bd94f53` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x256x256 | UINT8 | RGB888P | WHD |
| outputs | 1 tensor | | | |

## Package

Directory `model/c1200/fastvit_t8-c1200/`, compiled from [`conversion/configs/c1200/fastvit_t8-c1200/classify.yaml`](../../../conversion/configs/c1200/fastvit_t8-c1200/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `fastvit_t8.ModelGraph.bin` | 336 | `8510401a08e15e8e46f296b8b754bfd1127a65ecc49ef7a81b0d93571dfcc36e` |
| `fastvit_t8.ModelGraph.bin.txt` | 5,723 | `10d6da06730b24360d1d93fe38f1f4833f9fc303ca50cf6fd8ab870e7b52ed92` |
| `fastvit_t8.meta` | 1,549 | `39e90dddc87dcc3ae6f4c001e7db3814de5c0a50ccbf8a3197027c30f5353ea1` |
| `fastvit_t8.sdag.bin` | 29,952 | `b438bcbdf0bbd78fb3bec105510e6864826fdb46f560ae928e3fb79799b7d9b0` |
| `weights.bin` | 11,000,576 | `135ad68227700b1c68e09ce369f37568d641ec27e16cc3ca90cb3a797b3bcfa0` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 fastvit_t8
sh tools/benchmark.sh fastvit_t8 --chip c1200
```
