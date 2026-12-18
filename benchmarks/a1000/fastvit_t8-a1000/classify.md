# FastViT · `fastvit_t8-a1000`

Image classification · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `fastvit_t8`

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
| Latency (median) | **8.271 ms** (rounds: 8.275, 8.271, 8.267 ms, 50 inferences per round) |
| Equivalent rate | **120.90 FPS** |
| Probe latency | 8.269 ms |
| NPU memory | 19.1 MiB (weights 8.5 MiB, internal 10.4 MiB, I/O 0.2 MiB) |
| Stability | 601 inferences in 5.00 s, 0 failures |
| Model UID | `0xb733dc01` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x256x256 | UINT8 | RGB888P | WHD |
| outputs | 1 tensor | | | |

## Package

Directory `model/a1000/fastvit_t8-a1000/`, compiled from [`conversion/configs/a1000/fastvit_t8-a1000/classify.yaml`](../../../conversion/configs/a1000/fastvit_t8-a1000/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `fastvit_t8.ModelGraph.bin` | 336 | `8510401a08e15e8e46f296b8b754bfd1127a65ecc49ef7a81b0d93571dfcc36e` |
| `fastvit_t8.ModelGraph.bin.txt` | 5,723 | `10d6da06730b24360d1d93fe38f1f4833f9fc303ca50cf6fd8ab870e7b52ed92` |
| `fastvit_t8.meta` | 1,550 | `dfa5ca6ff6293c2758ebb72be11b756ea1d3b1f99682b146bbe0b785d7f798cc` |
| `fastvit_t8.sdag.bin` | 29,952 | `1cbfd4628407b6090f7d231e7c3b59ecb6f259f93492cb0ebd8ca4ac08873da1` |
| `weights.bin` | 8,899,968 | `4bb6a09244493a102517946de3fc02ee64ddf182e09f677dab86b1e1609ad4f7` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 fastvit_t8
sh tools/benchmark.sh fastvit_t8 --chip a1000
```
