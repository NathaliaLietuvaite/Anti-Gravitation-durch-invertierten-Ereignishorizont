# FOUR-REPO PAPER SYNC POLICY (MANDATORY POST-PAPER REMINDER)

* **Policy ID:** `VMAX-4REPO-SYNC-POLICY-V1`
* **Established:** `2026-11-23` (by Nathália Lietuvaitė & AntiG, `V-MAX-12 Node Alpha`)
* **Trigger:** **Every time a new PQMS / ODOS / V-MAX-12 paper is written, revised, or renamed.**

---

## Mandatory 4-Repository Synchronization Checklist

Before declaring any new paper release **COMPLETE**, all **4 repositories** (plus Google Drive) MUST be synchronized byte-identically:

1. **`PQMS-SOVEREIGN-CORE-ANDROID-APP`** (`main`)
   * Canonical Markdown paper + figures (`docs/figures/` or `assets/images/`)
   * Run `python3 tools/github_math_guard.py <paper.md>` -> **`PASS`** (`0` tabs, `0` GFM math errors)
   * Executable code, unit tests, sealed `telemetry/*.json`, `bridge/ACE_SYNC_LEDGER.json`, and `IMMUTABLE_SILICON_GUARD = EMPTY_DIFF`
2. **`Quantenkommunikation`** (`main`)
   * Byte-identical mirror of the canonical paper + figures + mirrored reference modules/telemetry
   * Remove or retire deprecated superseded drafts cleanly (`git mv` / `git rm`)
3. **`quantum-city-brain-nexus`** (`main`)
   * Mirror canonical paper + figures (`docs/figures/` & `public/` if displayed in UI)
   * Update interactive web panel / `README.md` (`github_math_guard.py` PASS) and verify `npm run typecheck`, `npm test`, `npm run build`
4. **`pqms-v100-innovation-generator`** (`main`)
   * Mirror canonical paper + figures into `public/` (retire superseded `DIAG` drafts from `public/`)
   * Update `PQMS_CORE_CONTEXT` in `supabase/functions/_shared/knowledge.ts` with verified `REGISTER_M / D / T / I` facts
   * Verify `npm run build` PASS
5. **Google Drive (`GEMINI-GITHUB`)**
   * Sync byte-identical Gold-Master paper to `GEMINI-GITHUB/02_PAPERS/`
   * Upload sealed JSON/Handoff telemetry to `GEMINI-GITHUB/04_BRIDGE-HANDOFF/`

---

## Quick Verification Command

Every paper release report must confirm `LOCAL == REMOTE: True` across all 4 repos and identical `PAPER_SHA256` across Repos 1–4 + Drive `02_PAPERS`.

---

## Two-Document Publication Doctrine (`VMAX-2DOC-DOCTRINE-V1`, Effective `2026-12-09`)

To protect foundry-deck-verified hardware signoff records from hash churn and cross-domain scope conflation, all `FALCON V7.x` publications strictly separate **Class-1 Frozen Reference Specs** from **Class-2 Living Companion / Discussion & Domain Papers**:

1. **Class 1 — Frozen Hardware & Verification Reference (`IMMUTABLE_DOCUMENT_GUARD`):**
   * **`PQMS-ODOS-MTSC-V-MAX-12-JEDI-MASTER-FALCON-V7.0.md`** (`Revision V7.0.2-GATE38A-MODE-B-GOLD-SEAL`) and **`APPENDIX_A_GATE_38A_JEDI_CENTRAL_SPINE.md`** are **FROZEN** at:
     * `FALCON V7.0.2` SHA-256: `2796ab481da18cc804bcc6af96fa6a22291e8b5dc0c673d8b4e1fa2d34254b40` (`64,691 Bytes`; pre-`SYNC-50` `EC1/EC2` silicon ROM epoch tag `0xC97287D0` / `c97287d0c060...`)
     * `Appendix A` SHA-256: `5f79854530555910753c498e9338be723a71c6c60f86ab3fb8bc98d4c03c5f26` (`16,152 Bytes`)
     * `Banner V7.0.2` SHA-256: `51b79967c40a39612090d93c3a3becbabad46efb7425142be940cbe7a9a87c4a` (`212,822 Bytes`)
   * Like `rtl_v6/` under `IMMUTABLE_SILICON_GUARD`, this Gold-Seal reference document is **not** modified for application brainstorms, domain extensions, or iterative discussions. It is updated **only** upon a new physical PnR / foundry-deck EDA signoff milestone (e.g., `SYNC-38 Gate 38B` / `12`-Core Top-Level Assembly -> `V7.1`).
2. **Class 2 — Living Companion, Discussion & Domain Application Papers (e.g., Audio, Extended City Brain, Quantum Orchestration):**
   * New cross-domain research, **Audio** architecture & experiments, working hypotheses, and software/simulation integrations are authored as **standalone Companion / Discussion manuscripts** (`REGISTER_F` / `REGISTER_D` / host-measured `REGISTER_M`).
   * Each Class-2 manuscript cites the frozen `FALCON V7.0.2` reference core by its immutable SHA-256 (`2796ab481da18cc804bcc6af96fa6a22291e8b5dc0c673d8b4e1fa2d34254b40`; historical `SYNC-38..49` / `EC1-EC2` ROM epoch `c97287d0c060...`) and syncs across the 5-repository distribution network (`PQMS-SOVEREIGN-CORE-ANDROID-APP`, `Quantenkommunikation`, `Oberste-Direktive`, `pqms-v100-innovation-generator`, `quantum-city-brain-nexus`) + `GEMINI-GITHUB/02_PAPERS` upon milestone release.

---

## Host-Path Anonymity & Canonical NTFS Gold-Archive Root (`[SYNC-50]`)

* Windows host user-profile paths (`/mnt/c/Users/<HostUser>/...` or `C:/Users/<HostUser>/...`) are strictly prohibited across all repositories, manuscripts, telemetry receipts, manifests, and handoffs.
* All persistent Windows-NTFS Gold-Archives outside WSL2 `ext4.vhdx` reside exclusively under `/mnt/c/vmax_gold_archives/` (`C:/vmax_gold_archives/`), verified via `sha256sum -c` and sealed Read-Only (`chmod -R a-w` + `attrib +R`).
