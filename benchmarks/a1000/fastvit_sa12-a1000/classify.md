# FastViT · `fastvit_sa12-a1000`

Image classification · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `fastvit_sa12`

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
| Latency (median) | **12.158 ms** (rounds: 12.157, 12.159, 12.158 ms, 50 inferences per round) |
| Equivalent rate | **82.25 FPS** |
| Probe latency | 12.178 ms |
| NPU memory | 20.1 MiB (weights 17.5 MiB, internal 2.5 MiB, I/O 0.2 MiB) |
| Stability | 410 inferences in 5.01 s, 0 failures |
| Model UID | `0x7bb3bf36` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x256x256 | UINT8 | RGB888P | WHD |
| outputs | 1 tensor | | | |

## Package

Directory `model/a1000/fastvit_sa12-a1000/`, compiled from [`conversion/configs/a1000/fastvit_sa12-a1000/classify.yaml`](../../../conversion/configs/a1000/fastvit_sa12-a1000/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `fastvit_sa12.ModelGraph.bin` | 528 | `95717ca683db3f54271b297274910e84502d5cbc70a1773a16a678f6ef004446` |
| `fastvit_sa12.ModelGraph.bin.txt` | 9,187 | `5413461649b10fe69eb35fa360eca7f99de328790140109d43a36197461af7fb` |
| `fastvit_sa12.meta` | 1,553 | `20ef16e3b00e5c24796dad3fd0137dc3747bf1d2e783122d9031d169b129c0df` |
| `fastvit_sa12.sdag.bin` | 72,448 | `6b37ce4ae617b201f30d3b582582d12651fb0de2233507a1cd5c8b405abd1719` |
| `weights.bin` | 18,301,440 | `5acacfed2576608c208bace8fb2cfdc41c6b12629e26ecd6203a679a76682e01` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 fastvit_sa12
sh tools/benchmark.sh fastvit_sa12 --chip a1000
```
