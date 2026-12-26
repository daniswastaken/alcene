# Alcene Ousia Roadmap

> [!NOTE]
> 16-week end-to-end build plan for **Alcene Ousia** (`39,334,400` params → `16,025,792 B` packed binary) targeting Alcene Spark compute units under a **30 hr/wk** Kaggle GPU budget.

## Timeline Overview

| Weeks | Phase | Focus | Description |
| :--- | :--- | :--- | :--- |
| **W1–2** | [Model & Infra](#phase-1-model-and-infra-w1-2) | Architecture & resumable training infra | Implement the 39.3M Llama-style architecture (`RoPE`, `GQA`, `SwiGLU`, `RMSNorm`) and resumable training pipeline. Necessary to verify exact parameter geometry and lossless checkpoint recovery before spending Kaggle GPU quota on multi-week runs. |
| **W3** | [Parity & Dry Run](#phase-2-parity-and-dry-run-w3) | Binary packer & silicon dry run | Build the `16,025,792 B` binary packer, boot dummy weights on hardware, and run a `500M–1B` token DDP smoke test. Necessary to catch PSRAM/`mmap` layout bugs and training instabilities early before committing to full pretraining. |
| **W4–8** | [Stage 1a: Pretrain](#phase-3-stage-1a-pretrain-w4-8) | Base pretraining & SFT mix prep | Pretrain the base language model across shards `0..22` while preparing the SFT mix locally. Necessary to build core language understanding, world knowledge, and representation quality that downstream QA depends on. |
| **W9–10** | [Stage 1b: SFT](#phase-4-stage-1b-sft-w9-10) | FP32 teacher SFT & eval suite | Fine-tune the pretrained base into an FP32 QA teacher and lock the 15-prompt `BENCH_SUITE`. Necessary to teach chat formatting, clean EOS stopping, and create a strong teacher reference for distillation. |
| **W11–13** | [Stage 2: QAD](#phase-5-stage-2-qad-w11-13) | Quantization-aware distillation | Distill the FP32 teacher into a low-bit quantized student (`Q3_0_G128`, `Q4_0_G128`, `A8`) via STE, KL divergence, and 5-layer cosine loss. Necessary to compress the model into Alcene Spark's memory footprint while preserving QA accuracy. |
| **W14–16** | [Export & Silicon](#phase-6-export-and-silicon-w14-16) | C parity, flashing & tile tuning | Verify C vs PyTorch numerical parity, flash the packed model onto silicon, and tune `PREFILL_TILE`. Necessary to prove faithful on-device inference and achieve target token throughput over `COM4`. |

---

## Phase Breakdown

### Phase 1: Model and Infra (W1-2)

- **Local (Learn & Code)**
  - [ ] Study RoPE, GQA, SwiGLU, and RMSNorm
  - [ ] Implement `llama.py` (`39,334,400` params)
  - [ ] Set up Git + Hugging Face Hub auto-resume
- **Kaggle GPU (`30 hr/wk` cap)**
  - [ ] 1-batch overfit test
  - [ ] 5-minute checkpoint & resume test
- **Exit Gate**
  - Exact parameter count (`39,334,400`)
  - Lossless checkpoint resume

---

### Phase 2: Parity and Dry Run (W3)

- **Local (Learn & Code)**
  - [ ] Write binary packer (`16,025,792 B`)
  - [ ] Flash dummy weights to verify PSRAM / `mmap`
- **Kaggle GPU (`30 hr/wk` cap)**
  - [ ] `500M–1B` token DDP test run
- **Exit Gate**
  - Loss drops cleanly
  - Chip boots dummy binary

---

### Phase 3: Stage 1a Pretrain (W4-8)

- **Local (Learn & Code)**
  - [ ] Build SFT mix (`alpaca-cleaned`, `sciq`, `smol-smoltalk` `≤ 256` tok, synthetic)
  - [ ] Study SFT & QAD techniques
- **Kaggle GPU (`30 hr/wk` cap)**
  - [ ] Train shards `0..22` (`~15–25 hr/wk` background)
- **Exit Gate**
  - Validation PPL plateau on `shard_00059`

---

### Phase 4: Stage 1b SFT (W9-10)

- **Local (Learn & Code)**
  - [ ] Lock 15-prompt `BENCH_SUITE`
  - [ ] Fix EOS & chat formatting
- **Kaggle GPU (`30 hr/wk` cap)**
  - [ ] Train FP32 teacher (`~2–6 hrs` total)
- **Exit Gate**
  - `resp_PPL < 7.5`
  - EOS `≥ 13/15`

---

### Phase 5: Stage 2 QAD (W11-13)

- **Local (Learn & Code)**
  - [ ] Code STE (`Q3_0_G128`, `Q4_0_G128`, `A8`)
  - [ ] Implement KL divergence (`T = 2.0`) and 5-layer cosine loss
- **Kaggle GPU (`30 hr/wk` cap)**
  - [ ] Train/tune student (`70%` SFT + `30%` `shard_00059`)
- **Exit Gate**
  - `resp_PPL ≤ 8.0`
  - `BENCH_SUITE ≥ 9/15`

---

### Phase 6: Export and Silicon (W14-16)

- **Local (Learn & Code)**
  - [ ] Verify C vs PyTorch logit diff `< 10⁻³`
  - [ ] Flash chip
  - [ ] Tune `PREFILL_TILE=6`
- **Kaggle GPU (`30 hr/wk` cap)**
  - [ ] Idle (or quick QAD fix if needed)
- **Exit Gate**
  - `COM4 ≥ 1.484 tok/s`
  - EOS `≥ 12/15`

---

## Implementation To-Do

| Status | Stage | Task | Target / Deliverable |
| :---: | :--- | :--- | :--- |
| `[ ]` | W1–2 · Model & Infra | Study RoPE, GQA, SwiGLU, and RMSNorm | Architecture notes & math verified |
| `[ ]` | W1–2 · Model & Infra | Implement model architecture | `llama.py` (`39,334,400` params exact) |
| `[ ]` | W1–2 · Model & Infra | Set up Git + HF Hub checkpoint sync | Lossless auto-resume script |
| `[ ]` | W1–2 · Model & Infra | Run 1-batch overfit & 5-min resume test on Kaggle | Verified loss convergence & resume parity |
| `[ ]` | W3 · Parity & Dry Run | Write binary weight packer | `16,025,792 B` packed binary |
| `[ ]` | W3 · Parity & Dry Run | Flash dummy weights to Alcene Spark | PSRAM / `mmap` boot verified |
| `[ ]` | W3 · Parity & Dry Run | Run `500M–1B` token DDP test on Kaggle | Clean loss curve, zero DDP bugs |
| `[ ]` | W4–8 · Stage 1a: Pretrain | Build SFT dataset mix (`alpaca-cleaned`, `sciq`, `smol-smoltalk ≤ 256` tok, synthetic) | Tokenized SFT mix ready |
| `[ ]` | W4–8 · Stage 1a: Pretrain | Study SFT & QAD pipelines | Distillation & SFT design locked |
| `[ ]` | W4–8 · Stage 1a: Pretrain | Pretrain shards `0..22` on Kaggle (`~15–25 hr/wk`) | Val PPL plateau on `shard_00059` |
| `[ ]` | W9–10 · Stage 1b: SFT | Lock 15-prompt evaluation suite | `BENCH_SUITE` finalized |
| `[ ]` | W9–10 · Stage 1b: SFT | Fix chat template & EOS token handling | Clean turn termination |
| `[ ]` | W9–10 · Stage 1b: SFT | Train FP32 teacher on Kaggle (`~2–6 hrs`) | `resp_PPL < 7.5`; EOS `≥ 13/15` |
| `[ ]` | W11–13 · Stage 2: QAD | Implement STE quantizers (`Q3_0_G128`, `Q4_0_G128`, `A8`) | Quantized linear/activation modules |
| `[ ]` | W11–13 · Stage 2: QAD | Implement KL (`T = 2.0`) + 5-layer cosine loss | QAD training loop |
| `[ ]` | W11–13 · Stage 2: QAD | Train & tune student (`70%` SFT + `30%` `shard_00059`) | `resp_PPL ≤ 8.0`; `BENCH_SUITE ≥ 9/15` |
| `[ ]` | W14–16 · Export & Silicon | Verify C vs PyTorch numerical parity | Logit diff `< 10⁻³` |
| `[ ]` | W14–16 · Export & Silicon | Flash quantized binary & tune `PREFILL_TILE=6` | `COM4 ≥ 1.484 tok/s`; EOS `≥ 12/15` |
