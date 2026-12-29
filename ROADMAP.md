# Alcene Ousia Roadmap

> [!NOTE]
> 16-week learning and build plan for **Alcene Ousia** (`39,334,400` params → `16,025,792 B` mixed 4/3-bit binary, `V = 7,680`) targeting **Alcene Spark** (`ESP32-S3-N16R8`: 16 MB flash, 8 MB PSRAM) using **Modal's `$30/mo` free compute**.

## Modal Setup (Zero-Waste Rules)

- **Single GPU, BF16:** No multi-GPU DDP needed. Benchmark `L4` (`$0.74/hr`), `L40S` (`$1.99/hr`), and `H100` (`$4.29/hr`) for 2 minutes first, then pick the cheapest per token (`L40S` finishes `20B` tokens in `~9–12 hr` for `~$20–$26`).
- **CPU for data:** Tokenize and shard on Modal CPU workers (`~$0.50–$1.00`), never on a GPU.
- **Free Volume storage:** Modal includes **1 TiB/mo** of Volume storage free (`$0.09/GiB/mo` only above 1 TiB). Keep all `~40 GB` shards and checkpoints directly on a Modal Volume (`$0/mo`, zero re-download overhead).

## Timeline Overview

| Weeks | Modal Spend | Phase | Focus |
| :--- | :---: | :--- | :--- |
| **W1–2** | Month 1 (`~$2`) | [Model & Infra](#phase-1-model-and-infra-w1-2) | Study transformer basics, write `llama.py` (`39,334,400` params), set up Modal resume |
| **W3–4** | Month 1 (`~$3`) | [Data & Dry Run](#phase-2-data-and-dry-run-w3-4) | Train `V = 7,680` tokenizer, shard `20.12B` tokens on CPU, boot dummy binary on Spark, `500M–1B` smoke test |
| **W5–8** | Month 2 (`~$20–$26`) | [Stage 1: Pretrain](#phase-3-stage-1-pretrain-w5-8) | Pretrain `18.00B` Main + `2.00B` Annealing on Modal; prepare `30.0M` SFT data locally |
| **W9–10** | Month 3 (`~$2`) | [Stage 2: SFT](#phase-4-stage-2-sft-w9-10) | Lock 15-prompt `BENCH_SUITE`, train teacher on `30.0M` SFT mix (`~3 min/run`) |
| **W11–12** | Month 3 (`~$5–$10`) | [Stage 3: QAD](#phase-5-stage-3-qad-w11-12) | Quantize with STE (`Q3_0_G128`, `Q4_0_G128`, `A8`) + KL on `200.0M` tokens (`~20 min/run`) |
| **W13–16** | Month 4 (`$0`) | [C Engine & Silicon](#phase-6-c-engine-and-silicon-w13-16) | Build ESP32-S3 C runtime, verify PyTorch match, flash Alcene Spark, tune `PREFILL_TILE = 6` |

See [`README.md#datasets`](README.md#datasets) for exact dataset ratios and token counts.

---

## Phase Breakdown

### Phase 1: Model and Infra (W1-2)

- **Local**
  - [ ] Study `RoPE`, `GQA`, `SwiGLU`, and `RMSNorm`
  - [ ] Implement `llama.py` (`39,334,400` params) and Modal Volume checkpoint auto-resume
- **Modal (Month 1, `~$1–$2`)**
  - [ ] 1-batch overfit test & 5-minute resume test
  - [ ] 2-minute speed test on `L4`, `L40S`, and `H100` to pick the cheapest GPU
- **Exit Gate**
  - Exact parameter count (`39,334,400`)
  - Lossless checkpoint resume

---

### Phase 2: Data and Dry Run (W3-4)

- **Local**
  - [ ] Write dataset filter/mix script and synthetic arithmetic + Python generator
  - [ ] Write mixed 4/3-bit binary packer (`16,025,792 B`) and flash dummy weights to **Alcene Spark** (`mmap` + PSRAM check)
- **Modal (Month 1, `~$2–$3`)**
  - [ ] Train `V = 7,680` BPE tokenizer (`0–9` single digits) on `500M–1.0B` sample (CPU)
  - [ ] Shard `20.00B` train + `20.0M` `val_holdout` + `100.0M` `qad_replay` onto Modal Volume (CPU)
  - [ ] Run `500M–1B` token smoke test on winning GPU
- **Exit Gate**
  - Loss drops cleanly with no data bottleneck
  - Alcene Spark boots dummy binary

---

### Phase 3: Stage 1 Pretrain (W5-8)

- **Local**
  - [ ] Study SFT and QAD
  - [ ] Build `30.0M` SFT mix (`80.0%` `smol-smoltalk`, `7.0%` Python, `6.5%` arithmetic, `6.0%` `sciq`, `0.5%` identity; drop `> max_seq_len`)
- **Modal (Month 2, `~$20–$26`)**
  - [ ] Train `18.00B` Main Phase + `2.00B` Annealing Phase (`~9–12 hr` total across checkpoints)
- **Exit Gate**
  - Validation PPL plateaus on `val_holdout` (`20.0M` tokens)

---

### Phase 4: Stage 2 SFT (W9-10)

- **Local**
  - [ ] Lock 15-prompt `BENCH_SUITE`
  - [ ] Verify chat template, assistant-only loss, and `<eos>` stopping
- **Modal (Month 3, `~$1–$2`)**
  - [ ] Train teacher on `30.0M` SFT mix (`~2–4 min/run`)
- **Exit Gate**
  - `resp_PPL < 7.5`
  - EOS `≥ 13/15`

---

### Phase 5: Stage 3 QAD (W11-12)

- **Local**
  - [ ] Code mixed 4/3-bit STE quantizers (`Q4_0_G128` embeddings/LM head/attention, `Q3_0_G128` FFN, `A8`)
  - [ ] Code KL loss (`T = 2.0`) + optional 5-layer cosine loss
- **Modal (Month 3, `~$5–$10`)**
  - [ ] Run quick `10M`-token check (`~$0.05`) to see if cosine loss helps
  - [ ] Train student on `200.0M` tokens (`60.0%` SFT + `40.0%` `qad_replay`, `~15–25 min/run`)
- **Exit Gate**
  - `resp_PPL ≤ 8.0`
  - `BENCH_SUITE ≥ 9/15`

---

### Phase 6: C Engine and Silicon (W13-16)

- **Local**
  - [ ] Build ESP32-S3 one-layer-at-a-time C engine (`mmap` + PSRAM)
  - [ ] Verify C vs PyTorch logit diff `< 10⁻³`
  - [ ] Flash Alcene Spark and tune `PREFILL_TILE = 6`
- **Modal (Month 4, `$0` — `$30` reserve)**
  - [ ] Idle (quick QAD fix only if needed)
- **Exit Gate**
  - `COM4 ≥ 1.484 tok/s`
  - EOS `≥ 12/15`

---

## Implementation To-Do

| Status | Stage | Task | Target |
| :---: | :--- | :--- | :--- |
| `[ ]` | W1–2 · Model & Infra | Study `RoPE`, `GQA`, `SwiGLU`, `RMSNorm` | Notes verified |
| `[ ]` | W1–2 · Model & Infra | Build `llama.py` & Modal auto-resume | `39,334,400` params + resume pass |
| `[ ]` | W1–2 · Model & Infra | 2-min `L4` / `L40S` / `H100` benchmark | Cheapest GPU locked |
| `[ ]` | W3–4 · Data & Dry Run | Train `V = 7,680` tokenizer & shard `20.12B` tokens | `uint16` shards on Modal Volume |
| `[ ]` | W3–4 · Data & Dry Run | Build mixed 4/3-bit packer & boot dummy binary on Spark | `16,025,792 B` binary + PSRAM boot |
| `[ ]` | W3–4 · Data & Dry Run | Run `500M–1B` token smoke test | Clean loss curve |
| `[ ]` | W5–8 · Stage 1 Pretrain | Pretrain `18.00B` Main + `2.00B` Annealing | `val_holdout` PPL plateau |
| `[ ]` | W5–8 · Stage 1 Pretrain | Prepare `30.0M` SFT mix locally | Filtered SFT data ready |
| `[ ]` | W9–10 · Stage 2 SFT | Lock `BENCH_SUITE` & chat/EOS format | Clean turn stopping |
| `[ ]` | W9–10 · Stage 2 SFT | Train SFT teacher on Modal | `resp_PPL < 7.5`; EOS `≥ 13/15` |
| `[ ]` | W11–12 · Stage 3 QAD | Code STE (`Q3_0_G128`, `Q4_0_G128`, `A8`) + KL | Quantized modules ready |
| `[ ]` | W11–12 · Stage 3 QAD | Train student (`120.0M` SFT + `80.0M` replay) | `resp_PPL ≤ 8.0`; `BENCH ≥ 9/15` |
| `[ ]` | W13–16 · C Engine | Build ESP32-S3 C engine & check PyTorch parity | Logit diff `< 10⁻³` |
| `[ ]` | W13–16 · C Engine | Flash Alcene Spark & tune `PREFILL_TILE = 6` | `COM4 ≥ 1.484 tok/s`; EOS `≥ 12/15` |
