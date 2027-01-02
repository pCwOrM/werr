<div align="center">

# WERR
### Constant-Storage (24-Byte) Fractal Reflex Decision Engine · Waves & Errors

[![arXiv Flagship: 2611.32393](https://img.shields.io/badge/arXiv-2611.32393_%7C_2609.25498_%7C_2609.33066-b31b1b.svg?logo=arxiv&logoColor=white)](https://arxiv.org/abs/2611.32393)
[![alphaXiv: 2609.25498](https://img.shields.io/badge/alphaXiv-2609.25498_(Poster%20v2)-6d28d9.svg)](https://www.alphaxiv.org/abs/2609.25498)
[![Elsevier SSRN](https://img.shields.io/badge/SSRN-7659198_(v4.0)_%7C_7641538_%7C_7626279_%7C_7741559_%7C_7786198-005a9c.svg?logo=elsevier&logoColor=white)](https://dx.doi.org/10.2139/ssrn.7786198)
[![Hugging Face: WERR Lab](https://img.shields.io/badge/Hugging_Face-WERR_Lab_%C2%B7_9_Papers_%C2%B7_2_Models_%C2%B7_2_Datasets_%C2%B7_1_Space-FFD21E.svg?logo=huggingface&logoColor=black)](https://huggingface.co/werr-lab)
[![License: BSL 1.1](https://img.shields.io/badge/License-BSL_1.1-0ea5e9.svg)](LICENSE)
[![Gemma 4 SWE Agent: Apache 2.0](https://img.shields.io/badge/Gemma4_SWE_Agent-Apache_2.0-22c55e.svg)](gemma4_swe_agent/LICENSE)
[![Kaggle Paper DOI](https://img.shields.io/badge/Kaggle_Paper-10.34740%2Fkaggle%2Fw%2F125932-20beff.svg)](https://doi.org/10.34740/kaggle/w/125932)
[![Formal Verification: Lean 4](https://img.shields.io/badge/Lean_4-0_sorry_(Verified)-10b981.svg)](https://github.com/pCwOrM/gap-lean4-port)
[![GAP Phase 3 (v0.3.0)](https://img.shields.io/badge/GAP_Phase_3_(v0.3.0)-10.5281%2Fzenodo.24448459-024dad.svg)](https://doi.org/10.5281/zenodo.24448459)
[![Python: 3.10+](https://img.shields.io/badge/Python-3.10%20|%203.11%20|%203.12-6366f1.svg)](https://pypi.org/project/werrio/)
[![Concept DOI](https://img.shields.io/badge/Concept_DOI-10.5281%2Fzenodo.22867425-024dad.svg)](https://doi.org/10.5281/zenodo.22867425)
[![Foundational DOI](https://img.shields.io/badge/Foundational_DOI-10.5281%2Fzenodo.22774934_(v4.0)-f59e0b.svg)](https://doi.org/10.5281/zenodo.22774934)
[![AutoPrize OpenBLAS #1](https://img.shields.io/badge/AutoPrize_OpenBLAS-%231_Champion_(Lexovian_%C2%B7_64_pts_%C2%B7_10%2F10)-f59e0b.svg)](https://autoprize.org/u/Lexovian)
[![NSF ICARM](https://img.shields.io/badge/NSF_ICARM-230_Curves_%C2%B7_30x_%231_Gold-0ea5e9.svg)](https://elliptic-rank.icarm.cloud/user/114)
[![Schönhage Record](https://img.shields.io/badge/Sch%C3%B6nhage_Tensor-%E2%88%92377%2C890_Wires_(CrocSwap_%23226)-10b981.svg)](https://github.com/CrocSwap/integer-mult-bounds/pull/226)
[![Featured: Awesome Physics & Lean 4](https://img.shields.io/badge/Featured-Awesome_Physics_%2316_%7C_Best_of_Lean4_%23292-8b5cf6.svg)](https://github.com/wbierbower/awesome-physics/pull/16)
[![Awesome Jev (ICT-CAS): Author Verified](https://img.shields.io/badge/Awesome_Jev_(ICT--CAS)-Author_Verified_(arXiv%3A2609.25498)-f97316.svg)](https://github.com/boyuh/Awesome-Jev)

<p align="center">
  <b>A deterministic, procedural System-1 reflex engine that derives typed decisions directly from complex quadratic boundary dynamics—requiring a constant 24-byte coordinate seed (0 B hidden weight tensors, 0 B VRAM) and sub-microsecond compute latency.</b>
</p>

[Quickstart](#-quickstart-in-30-seconds) •
[Architecture](#-mathematical--formal-architecture) •
[Decision Primitives](#-the-three-typed-primitives) •
[Benchmarks](#-empirical-evaluation--benchmarks) •
[Formal Proofs](#-formal-verification-lean-4) •
[Ecosystem](#-the-werr-ecosystem) •
[Research Chronology](RESEARCH_CHRONOLOGY.md) •
[Türkçe Dokümantasyon](README_TR.md)

</div>

<p align="center">
  <img src="assets/demo.gif" alt="WERR Constant-Storage Reflex Engine Demo" width="820" />
</p>

## ⚡ 30-Second Quick Start

```bash
git clone https://github.com/pCwOrM/werr.git && cd werr
python examples/typed_reflex_quickstart.py
```

**Observed Output:**
```text
allowed: False (p=0.0001, conf=0.9998)
route  : rate_limiter (conf=0.9913)
risk   : 3.00 / 3.0
seed   : theta=(-0.7399, 0.1334, 129.5) = 24 bytes
```

## 🧠 Codebase Knowledge Graph & Call-Flow

> Explore the full AST dependency graph and call-flow architecture on a dedicated page (kept off the main README for fast scrolling):  
> **[`docs/ARCHITECTURE_GRAPH.md`](docs/ARCHITECTURE_GRAPH.md)** · Interactive Graph: [`docs/architecture/graph.html`](docs/architecture/graph.html) · Call-Flow Explorer: [`docs/architecture/callflow.html`](docs/architecture/callflow.html)

---

## 🏛️ The Paradigm

Contemporary artificial intelligence architectures rely predominantly on massive, dense parameter tensors. While effective for generative deliberation (System-2), deploying multi-gigabyte models for ultra-high-frequency reflex arbitration, edge gating, or on-chain logic incurs unsustainable computational latency, memory footprints, and non-deterministic hallucination risks.

**WERR (Waves & Errors)** introduces an orthogonal paradigm: **Procedural Reflex Inference**. Instead of storing billions of learned weights in memory, WERR treats decision boundaries as geometric invariants across the complex plane. Given an arbitrary natural language prompt, program state, or telemetry frame:

1. **Deterministic Projection:** The context is projected onto bounded coordinates in the complex plane $\mathbb{C}$.
2. **Iterative Orbital Dynamics:** The coordinate is evaluated through procedural polynomial escape trajectories ($z_{n+1} = z_n^2 + c$).
3. **Harmonic Reflex Extraction:** Three immutable typed decision primitives are derived in $\le 0.3\,\mu\text{s}$ on commodity CPUs or 32-byte storage slots on the Ethereum Virtual Machine (EVM).

```
Input Telemetry / Context
           │
           ▼
┌──────────────────────────────────────┐
│  Procedural Coordinate Projection    │  ◄── 24-byte coordinate seed
└──────────────────────────────────────┘
           │  c = x + iy ∈ ℂ
           ▼
┌──────────────────────────────────────┐
│   Orbital Complex Dynamics Engine    │  ◄── z_{n+1} = z_n^2 + c
└──────────────────────────────────────┘
           │  Escape radius & Lyapunov Lyapunov exponent
           ▼
┌─────────────────────────────────────────────────────────────┐
│                   Three Typed Primitives                    │
│   • noul   (Boolean binary gate: ALLOW / DENY)              │
│   • choice (Categorical quadrant: 0, 1, 2, 3)               │
│   • score  (Continuous severity metric: [0.0, 1.0])         │
└─────────────────────────────────────────────────────────────┘
```

---

## ⚡ Quickstart in 30 Seconds

WERR is published as a zero-dependency Python package and an open-source Rust/C core.

### Installation

```bash
pip install werrio
```

*Or install the latest release directly from GitHub:*

```bash
pip install git+https://github.com/pCwOrM/werr.git
```

### Basic Usage

```python
import werr

# Initialize the engine (loads immutable coordinate seeds in memory)
engine = werr.WerrEngine()

# 1. Binary Reflex Gate (noul): returns True or False
is_safe = engine.noul(
    question="Is this transaction payload safe to sign?",
    context="Transfer 0.05 ETH to verified contract 0x7a25... on Base L2"
)

# 2. Discrete Route Selector (choice): returns categorical integer index [0, 1, 2, 3]
route = engine.choice(
    question="Select the optimal execution lane:",
    options=["FastLane Atlas", "Private Sequencer", "Public Mempool", "Off-chain Solver"]
)

# 3. Continuous Severity Metric (score): returns float in range [0.0, 1.0]
risk_score = engine.score(
    question="Evaluate liquidation cascade vulnerability under 15% collateral drop",
    context="MetaMorpho Steakhouse USDC Vault · Borrow: $4.73B · Health Factor: 1.04"
)

print(f"Safety Gate: {is_safe} | Selected Route: {route} | Risk: {risk_score:.4f}")
```

---

## 📐 The Three Typed Primitives

WERR avoids ambiguous natural-language string outputs in automated runtime pipelines. Every evaluation resolves to one of three strictly typed invariants:

| Primitive | Mathematical Nature | Output Type | Primary Industry Use-Case |
| :--- | :--- | :---: | :--- |
| **`noul`** | Topological boundary separation | `bool` | High-throughput safety firewalls, agent action permits, guardrails. |
| **`choice`** | Orthogonal quadrant partition | `int` $\in \{0, 1, 2, 3\}$ | Multi-lane transaction routing, policy triage, heuristic branch selection. |
| **`score`** | Normalized Lyapunov escape velocity | `float` $\in [0.0, 1.0]$ | Dynamic DeFi fee computation, collateral shock scoring, anomaly ranking. |

---

## 🔬 Mathematical & Formal Architecture

WERR operates across an orthogonal 8-state ($2^3$) parameter matrix (v0.5.1), balancing domain routing, lexical ontology, and harmonic tuning:

* **Constant-Storage State Machine:** Operates without neural network weights. Execution memory footprint is $\le 128\,\text{KB}$ across runtime stacks.
* **Bounded Convergence:** Escape bounds are rigorously proved; the engine cannot hang, loop indefinitely, or consume unbounded stack frames.
* **Deterministic Replicability:** The identical seed and input context yield bit-exact outputs across x86-64 bare metal, ARM64 Apple Silicon, RISC-V edge microcontrollers, and EVM smart contracts.

---

## 🏆 Empirical Evaluation & Benchmarks

The procedural reflex paradigm has been validated across standardized benchmarks and real-time execution environments:

| Benchmark / Environment | Task & Domain | Baseline / Competitor | WERR Result | Performance Multiplier |
| :--- | :--- | :--- | :---: | :---: |
| **WindTunnel WebMCP** | 49 Complex Web Automation Scenarios | LLM-based autonomous agents | **49 / 49 Solved (100%)** | 0 tokens consumed, $\le 1\,\text{ms}$ step latency |
| **Snake AI Real-Time** | Continuous 60 FPS trajectory reflex | Laya-MLX (Dense PyTorch neural net) | **Surpasses MLX at 600 steps** | $40\times$ faster decision loop, zero GPU load |
| **Jevenator 2 Vision** | Real-time object tracking & triage | Maisa djev neural classifier | **Competitive parity** | $99.98\%$ reduction in memory footprint |
| **Base Morpho SVR** | Multi-call liquidation telemetry | Standard mempool searchers | **94.38% value recapture** | $\le 0.3\,\text{ms}$ solver margin compression |

> 📊 **Historical Benchmark Archive:** Complete ablation studies, JevBench grand matrix versions (v1.1 to v1.4.1), and 40-core Xeon gauntlet logs are recorded in [RESEARCH_CHRONOLOGY.md](RESEARCH_CHRONOLOGY.md).

---

## 🛡️ Formal Verification (Lean 4)

The core topological invariants, boundary escape inequalities, and discrete partition theorems of WERR are formally verified in the **Lean 4** interactive theorem prover with **0 `sorry`** statements.

* **Repository:** [`pCwOrM/gap-lean4-port`](https://github.com/pCwOrM/gap-lean4-port)
* **Preprint / Monograph:** Zenodo DOI: [`10.5281/zenodo.22974544`](https://doi.org/10.5281/zenodo.22974544)
* **Scope:** Machine-checked formal verification of Schreier-Sims sifting, cyclic quotient stability, and boundary containment under bounded perturbation.

---

## 🌐 The WERR Ecosystem

WERR serves as the foundational mathematical engine across a tri-fold architectural stack:

```
                          ┌─────────────────────────────┐
                          │            WERR             │
                          │   Core Mathematical Engine  │
                          │  Constant-Storage System-1 Reflex │
                          └──────────────┬──────────────┘
                                         │
                 ┌───────────────────────┴───────────────────────┐
                 ▼                                               ▼
  ┌─────────────────────────────┐                 ┌─────────────────────────────┐
  │          Werracle           │                 │           answerr           │
  │   On-Chain Decision Oracle  │                 │  Dual-Cognition Workspace   │
  │  DeFi Risk Radar & DaaS     │                 │ Natural Language Gating API │
  │   https://radar.werracle.com│                 │     https://answerr.me      │
  └─────────────────────────────┘                 └─────────────────────────────┘
```

* **`werr`:** Core algorithm, coordinate seeds, and native Python/Rust runtime libraries.
* **[`werracle`](https://github.com/pCwOrM/werracle):** Smart contract implementations, Q16.16 fixed-point Solidity escape math, Uniswap v4 hook templates, and [Werracle Risk Radar](https://radar.werracle.com).
* **[`answerr`](https://github.com/pCwOrM/answerr):** Dual-cognition workspace bridging System-2 deliberate natural language policy compilation with WERR System-1 deterministic execution.

---

## 📄 Academic Citation & Archival References

If you cite or replicate this research in scientific publications, please use the following citation metadata:

```bibtex
@software{dagli2026werr,
  author       = {Dagli, Volkan and Dagli, Zerrin and Dagli, Daghan},
  title        = {{werr: Constant-Storage Fractal System-One Decision Engine (Waves & Errors)}},
  month        = oct,
  year         = 2026,
  publisher    = {Zenodo},
  version      = {v0.5.1},
  doi          = {10.5281/zenodo.22774934},
  url          = {https://github.com/pCwOrM/werr}
}
```

* **Archival Preprint:** arXiv:2609.25498 `[cs.AI / math.DS]` ([https://arxiv.org/abs/2609.25498](https://arxiv.org/abs/2609.25498))
* **Full Research Chronology:** [`RESEARCH_CHRONOLOGY.md`](RESEARCH_CHRONOLOGY.md)

---


---

## 🏛️ Associated Formal Verification, World Records & Scientific Corpus

All monographs, formal Lean 4 specifications, and empirical datasets across the **WERR & ITouch Systems Research Group** are permanently archived on **CERN Zenodo**, **arXiv**, **Elsevier SSRN**, and **Hugging Face**.  
*(Primary links use **CERN Zenodo Concept DOIs / Çatı DOI**, which automatically resolve to the latest published version while preserving exact version-pinned reproducibility.)*

| # | Pillar / Monograph | Core Contribution & Focus | 👑 Concept DOI (Always Latest) | 📌 Latest Version DOI | arXiv / SSRN / Hugging Face & Verification Status | Primary Repository |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **01** | **Paper 1: FNS** | Constant-Storage Procedural Weight Derivation via Complex Quadratic Boundary Dynamics (v4.0) | [**`10.5281/zenodo.22774934`**](https://doi.org/10.5281/zenodo.22774934) | [`10.5281/zenodo.24495977`](https://doi.org/10.5281/zenodo.24495977) | [`arXiv:2611.32393 [cs.LG]`](https://arxiv.org/abs/2611.32393) • [**SSRN: 7659198**](https://papers.ssrn.com/abstract=7659198) • 4 Apertures, 10-Fold CV (`10.7x–129x` Flash) | [`pCwOrM/fractal-neural-synthesis`](https://github.com/pCwOrM/fractal-neural-synthesis) |
| **02** | **Paper 2: OED (v4.0.1)** | Orbital Error Dynamics: Boundary Surfing, Cauchy Escape & Adaptive Gradient Gating (v4.0.1) | [**`10.5281/zenodo.22896855`**](https://doi.org/10.5281/zenodo.22896855) | [`10.5281/zenodo.24899614`](https://doi.org/10.5281/zenodo.24899614) | [`arXiv:2609.30115`](https://arxiv.org/abs/2609.30115) (`v3 Live`) • [🤗 HF Paper](https://huggingface.co/papers/2609.30115) • `TR 2026/016285` | [`pCwOrM/fractal-neural-synthesis`](https://github.com/pCwOrM/fractal-neural-synthesis) |
| **03** | **Paper 3: WERR Map (v3.0)** | Universal Procedural Boundary Decision Map: Constant-Storage Real-Time Edge Triage Across Heterogeneous Domains | [**`10.5281/zenodo.22867425`**](https://doi.org/10.5281/zenodo.22867425) | [`10.5281/zenodo.24664572`](https://doi.org/10.5281/zenodo.24664572) | [`arXiv:2609.25498`](https://arxiv.org/abs/2609.25498) • [**`SSRN: 7786198`**](https://dx.doi.org/10.2139/ssrn.7786198) • [🤗 HF Paper](https://huggingface.co/papers/2609.25498) • [🤗 HF Dataset](https://huggingface.co/datasets/pCwOrM/werr_open_decisions) | [`pCwOrM/werr`](https://github.com/pCwOrM/werr) • [`pCwOrM/answerr`](https://github.com/pCwOrM/answerr) |
| **04** | **Paper 4: Werracle** | Constant-Storage EVM Procedural Oracles, Multi-Chain OEV Surveillance & Formal Models (v2.0) | [**`10.5281/zenodo.22942598`**](https://doi.org/10.5281/zenodo.22942598) | [`10.5281/zenodo.24732862`](https://doi.org/10.5281/zenodo.24732862) | [`arXiv:2609.30719`](https://arxiv.org/abs/2609.30719) • [**SSRN: 7626279**](https://papers.ssrn.com/abstract=7626279) • [🤗 HF Paper](https://huggingface.co/papers/2609.30719) | [`pCwOrM/werracle`](https://github.com/pCwOrM/werracle) • [`pCwOrM/werrealm`](https://github.com/pCwOrM/werrealm) |
| **05** | **Paper 5: Formal Lean 4 (v3)** | Constant-Storage Procedural Synthesis: Lean 4 Verification & Bare-Metal Gauntlet Validation (v3) | [**`10.5281/zenodo.22974543`**](https://doi.org/10.5281/zenodo.22974543) | [`10.5281/zenodo.24856848`](https://doi.org/10.5281/zenodo.24856848) | [`arXiv:2609.33066`](https://arxiv.org/abs/2609.33066) (`v2 Live`) • [🤗 HF Paper](https://huggingface.co/papers/2609.33066) • **Lean 4.21 (`20 Core Zero-Dep Theorems, 0 sorry`)** | [`pCwOrM/werr`](https://github.com/pCwOrM/werr) • [`pCwOrM/werracle`](https://github.com/pCwOrM/werracle) |
| **06** | **Paper 6: GAP-Lean4** | Machine-Checked Computational Group Theory: Schreier-Sims & BSGS Sifting (v2.0.1) | [**`10.5281/zenodo.23045503`**](https://doi.org/10.5281/zenodo.23045503) | [`10.5281/zenodo.25019442`](https://doi.org/10.5281/zenodo.25019442) | [`arXiv:2609.38492`](https://arxiv.org/abs/2609.38492) (`v2 Live`) • [🤗 HF Paper](https://huggingface.co/papers/2609.38492) • **Lean 4 (`100 Theorems, 0 sorry`)** | [`pCwOrM/gap-lean4-port`](https://github.com/pCwOrM/gap-lean4-port) |
| **07** | **Paper 7: Black Hole v6.1** | Unitary Black Hole Page Curve via Dynamical Horizon Orbifolds, Dual GKP Stabilizers, Procedural Yang-Baxter Braiding & Gate-Axis Overlap (v6.1) | [**`10.5281/zenodo.22961999`**](https://doi.org/10.5281/zenodo.22961999) | [`10.5281/zenodo.25873642`](https://doi.org/10.5281/zenodo.25873642) *(v6.1)* | `32 B` Yang-Baxter `R² = 0.999987` (`524,288×`) · `Q[i]` `0.0` drift (`T=1,000`) · Gate-Axis Overlap (`+0.441` nats) · RLT 3-Kernel Audit • **Lean 4.21 (`28 Constructive Theorems: 20 WERR + 8 PR #10, 0 sorry, 0 Classical.choice`)** | [`pCwOrM/fractal-neural-synthesis`](https://github.com/pCwOrM/fractal-neural-synthesis) • [`pCwOrM/werr`](https://github.com/pCwOrM/werr) |
| **08** | **Paper 8: WerrSoma** | Bio-Synthetic Neuromorphic Interfacing with 158K-Neuron *Drosophila* Connectome (v2) | [**`10.5281/zenodo.22996625`**](https://doi.org/10.5281/zenodo.22996625) | [`10.5281/zenodo.23072929`](https://doi.org/10.5281/zenodo.23072929) | `arXiv:submit/8161759` • [Live 3D Portal (`werrsoma.answerr.me`)](https://werrsoma.answerr.me/) • `TR 2026/016633` | [`Lexovian/WerrSoma`](https://github.com/Lexovian/WerrSoma) |
| **09** | **Paper 9: WerreduR** | Procedural Pedagogy: Resolving the Saturn School Disequilibrium Paradox (v4) | [**`10.5281/zenodo.22999420`**](https://doi.org/10.5281/zenodo.22999420) | [`10.5281/zenodo.23128224`](https://doi.org/10.5281/zenodo.23128224) | [**SSRN: 7641538**](https://papers.ssrn.com/abstract=7641538) *(Distributed)* • **Lean 4 (`7 Theorems, 0 sorry`)** • [Live Portal](https://pcworm.github.io/WerreduR/) | [`jesmaat/WerreduR`](https://github.com/jesmaat/WerreduR) • [`pCwOrM/WerreduR`](https://github.com/pCwOrM/WerreduR) |
| **10** | **Paper 10: Schönhage** | Bipartite Carrier Compression in Schönhage Trilinear Multiplication Tensors (v1) | [**`10.5281/zenodo.23268579`**](https://doi.org/10.5281/zenodo.23268579) | [`10.5281/zenodo.23268580`](https://doi.org/10.5281/zenodo.23268580) | [`arXiv:2610.14263`](https://arxiv.org/abs/2610.14263) • [🤗 HF Paper](https://huggingface.co/papers/2610.14263) • [CrocSwap #226 (`50d76881`)](https://github.com/CrocSwap/integer-mult-bounds/pull/226) | [`pCwOrM/integer-mult-bounds`](https://github.com/pCwOrM/integer-mult-bounds) |
| **11** | **Paper 11: Sun Language (*Güneş Dili*)** | Deterministic Morpho-Semantic Tokenization, 53-TET Field & Algebraic Morphotactics in Lean 4 (v2.0) | [**`10.5281/zenodo.23273005`**](https://doi.org/10.5281/zenodo.23273005) | [`10.5281/zenodo.25154049`](https://doi.org/10.5281/zenodo.25154049) | **Lean 4.21 (`73 Theorems, 0 sorry`)** • [Live Studio](https://pcworm.github.io/gunes-dili/) • [Library](https://pcworm.github.io/gunes-dili/library/) | [`pCwOrM/gunes-dili`](https://github.com/pCwOrM/gunes-dili) |
| **12** | **Paper 12: Niemeier A₈³** | Machine-Certified 24D Niemeier Lattice A₈³, K3 Hodge Duality & Umbral Moonshine (v1) | [**`10.5281/zenodo.23324066`**](https://doi.org/10.5281/zenodo.23324066) | [`10.5281/zenodo.23324067`](https://doi.org/10.5281/zenodo.23324067) | **Zenodo Archival Only** • **Lean 4 (`0 sorry, 0 axioms`)** • `χ(X) = 24` · `order(G_glue) = 27` · `ℓ = 9` | [`pCwOrM/niemeier-a8-umbral-moonshine`](https://github.com/pCwOrM/niemeier-a8-umbral-moonshine) |
| **13** | **Paper 13: GDT v3.0** | Machine-Certified Lean 4 Formalization of the General Divisor Theorem (v2) | [**`10.5281/zenodo.23316068`**](https://doi.org/10.5281/zenodo.23316068) | [`10.5281/zenodo.23425590`](https://doi.org/10.5281/zenodo.23425590) | **Lean 4 (`81 Theorems, 0 sorry`)** • v1 DOI: [`10.5281/zenodo.23316070`](https://doi.org/10.5281/zenodo.23316070) | [`pCwOrM/general-divisor-theorem`](https://github.com/pCwOrM/general-divisor-theorem) |
| **14** | **Paper 14: Elliptic Sieve** | Multi-Layer Algebraic Sieve & Vélu Isogeny Engine: 230 Curves on NSF ICARM (v1) | [**`10.5281/zenodo.23436282`**](https://doi.org/10.5281/zenodo.23436282) | [`10.5281/zenodo.23436283`](https://doi.org/10.5281/zenodo.23436283) | [**NSF ICARM Leaderboard (`user/114`)**](https://elliptic-rank.icarm.cloud/user/114): **30x #1 Gold Records**, 80 Top-3, 100% `log N` | [`pCwOrM/werr-elliptic-sieve`](https://github.com/pCwOrM/werr-elliptic-sieve) |
| **15** | **Paper 15: Empirical OEV** | Empirical OEV & Liquidation Dynamics: Chainlink SVR on Base & Ethereum L1 (v2) | [**`10.5281/zenodo.23623588`**](https://doi.org/10.5281/zenodo.23623588) | [`10.5281/zenodo.23642090`](https://doi.org/10.5281/zenodo.23642090) | [🤗 HF Dataset (`1.16k+ views, 126 likes`)](https://huggingface.co/datasets/pCwOrM/werracle-oev-liquidation-dataset-2026) • 94.4% Aggregate / 98.3% Median SVR Recapture | [`pCwOrM/werracle`](https://github.com/pCwOrM/werracle) • [`pCwOrM/werrealm`](https://github.com/pCwOrM/werrealm) |
| **16** | **Paper 16: Holomorphic Collatz & Maritime Cybernetics** | Spectral Stability, Fatou Basin Contraction, Hydrodynamic Control Barriers & Evidentiary Governance | [**`10.5281/zenodo.24060393`**](https://doi.org/10.5281/zenodo.24060393) | [`10.5281/zenodo.24060394`](https://doi.org/10.5281/zenodo.24060394) | [`arXiv:2611.11641`](https://arxiv.org/abs/2611.11641) • [**`SSRN: 7741559`**](https://dx.doi.org/10.2139/ssrn.7741559) • **Lean 4 (`20 Theorems, 0 sorry`, `CollatzAttractor.lean`)** • `TR 2026/020266` | [`pCwOrM/general-divisor-theorem`](https://github.com/pCwOrM/general-divisor-theorem) • [`pCwOrM/fractal-neural-synthesis`](https://github.com/pCwOrM/fractal-neural-synthesis) |
| **17** | **Paper 17: GAP-Lean4 Phase 3** | Permutation Group Orders (`GAP-0190`) & Orbit-Stabilizer BFS (`GAP-0247`) in Lean 4 (v0.3.0) | [**`10.5281/zenodo.24448458`**](https://doi.org/10.5281/zenodo.24448458) | [`10.5281/zenodo.24448459`](https://doi.org/10.5281/zenodo.24448459) | **Lean 4 (`30 Audited, 0 sorry`, Rung 3)** • **Rung 4a (`100/100` GAP `4.12.1` Witnesses)** | [`Lexovian/gap-lean4-port`](https://github.com/Lexovian/gap-lean4-port) |
| **22** | **Paper 22: Single-Seed Procedural XOR (Lean 4)** | Machine-Checked Single-Seed Procedural XOR & Complete 16/16 Two-Input Boolean Expressivity in Lean 4 | [**`10.5281/zenodo.24808067`**](https://doi.org/10.5281/zenodo.24808067) | [`10.5281/zenodo.25326149`](https://doi.org/10.5281/zenodo.25326149) *(v1.0.1)* | [`arXiv:2612.10752 [cs.LG]`](https://arxiv.org/abs/2612.10752) • [**`SSRN: 7836500`**](https://dx.doi.org/10.2139/ssrn.7836500) • [🤗 HF Paper](https://huggingface.co/papers/2612.10752) • **Lean 4.21 (`29 Zero-Dep Theorems, 0 sorry`)** • `95.49%` at `σ=0.15` (`30/30` Wins) | [`pCwOrM/fractal-neural-synthesis`](https://github.com/pCwOrM/fractal-neural-synthesis) |
| **HW** | **Edge Robotics Core** | Constant-Storage Embedded C/C++11 System-1 Reflex Kernel (`WerrCoreEdge.h` v0.5.1) | [**`10.5281/zenodo.22867425`**](https://doi.org/10.5281/zenodo.22867425) | [`10.5281/zenodo.22939253`](https://doi.org/10.5281/zenodo.22939253) | ATmega328P / ESP32 / RP2040 (`0 Bytes Heap`, `<128B Stack`, `TR 2026/016633`, `pico-dumen-hub#1` Merged · **Lean 4 `13 thms, 0 sorry`**) | [`pCwOrM/WERRobotics`](https://github.com/pCwOrM/WERRobotics) |


---

## 🏆 Global Records, Formal Proofs, Curated Awesome Merges & On-Chain Infrastructure

### 1. Certified Mathematical Records & Formal Verification (`0 sorry`)
* **🥇 AutoPrize OpenBLAS Matrix Multiply Challenge — 1st Place Champion (`$1,000` Prize · [`autoprize.org/u/Lexovian`](https://autoprize.org/u/Lexovian)):** Team co-author **Daghan Dagli** ([`@Lexovian` (GitHub)](https://github.com/Lexovian) · [`@Lexovian` (X)](https://x.com/Lexovian)) finished **#1 overall (`64` points, Jan 1, 2027)** as the **only entrant to score across all 10/10 matrix sizes** (`N=8` to `2048` + General NPOT), with **`5,255` accepted MIT-licensed C `challenge_gemm` kernels**, `12.85×` peak ratio vs. OpenBLAS, **#1** at `N=64` (`141.4` GFLOPS / `2.00×`), and **#2** at `N=256` & `General NPOT` (`3.24×`).
* **🥇 NSF ICARM Elliptic Curve Rank Leaderboard ([`elliptic-rank.icarm.cloud/user/114`](https://elliptic-rank.icarm.cloud/user/114)):** **230 certified high-rank elliptic curves** (`#4308–#4537`) over $\mathbb{Q}$ with **100% complete prime conductor factorization ($\log N$)** up to Rank $\ge 19$ (`#4323`), achieving **30 First-Place (#1 Gold) Records**, **80 Podium (Top-3)**, and **418 Top-10** placements across 43 categories (building upon the foundational fibration families of Elkies, Dujella, Rubinstein, and Klagsbrun; supported under NSF Grant `DMS-2425401`).
* **🥇 Schönhage Trilinear Multiplication Tensor Bound ([`arXiv:2610.14263`](https://arxiv.org/abs/2610.14263) • [`CrocSwap/integer-mult-bounds#226`](https://github.com/CrocSwap/integer-mult-bounds/pull/226)):** Constructive 15-round bipartite carrier matching at dimensions $h=23, 25$ eliminating 185 carrier roles and **377,890 physical wires** ($W = 177,284,805 \to 176,906,915$), certifying $\kappa = 826,215,307 / 20,000,000,000,000 \approx 4.131076535 \times 10^{-5}$ ($1.377\times$ net gain over PR #49), formally incorporated into `CrocSwap/integer-mult-bounds` (`commit 50d76881`) and verified in Lean 4 (`0 sorry`).
* **📐 1,642 Machine-Checked Theorems/Lemmas in Lean 4 (`17 Suites · 105 Files · 0 sorry`, plus `1,653` Curated External Axiom-Free Reference Theorems = `3,295` Searchable):**
  * **Lean-TR-Law (`pCwOrM/lean-tr-law` `v0.5.0`, Apache-2.0):** 441 original machine-checked Turkish legislation & human-rights treaty theorems (`27` files, `0 sorry`, zero Mathlib) bridged onto `lexifina/lean-us-law` (`75` CC0-1.0 universal legal logic theorems).
  * **Schönhage Trilinear Tensor Compression (`integer-mult-bounds`):** 397 theorems/lemmas (`0 sorry`, [`arXiv:2610.14263`](https://arxiv.org/abs/2610.14263) · [`10.5281/zenodo.23232541`](https://doi.org/10.5281/zenodo.23232541)).
  * **Computational Group Theory (`gap-lean4-port` Phases 1–3):** 100 theorems/lemmas in Phase 1–2 (`pCwOrM/gap-lean4-port`, `v2.0.1`, [`arXiv:2609.38492v2`](https://arxiv.org/abs/2609.38492) · [`10.5281/zenodo.25019442`](https://doi.org/10.5281/zenodo.25019442)) + 162 theorems/lemmas in Phase 3 (`Lexovian/gap-lean4-port`, `arXiv:submit/8416655 [cs.LO]`, [`10.5281/zenodo.24448459`](https://doi.org/10.5281/zenodo.24448459)).
  * **Erdős Problem #30 Sidon Formalizations (`9` Engines, `224` Theorems, `0 sorry`) & GDT (`v3.1.0`):** 91 theorems in Renewal, Zero-$\Psi$ Microscopic Bochner & Cyclic/Linear Anti-Hyperuniformity ([`10.5281/zenodo.25064340`](https://doi.org/10.5281/zenodo.25064340) · `arXiv:submit/8510442 [cs.LO]`) + 51 theorems in Universal-Field Galois Parity & Lasserre-2 ([`10.5281/zenodo.25069726`](https://doi.org/10.5281/zenodo.25069726) · `arXiv:submit/8511047 [cs.LO]`) + 82 theorems in Waves 42–46 ($O(1)$ Root-Disproof, Subgroup Carry-Sum, $1/11$ Spatial-Residue Uncertainty & `C1` Spectral Idempotency) · **General Divisor Theorem (`GDT v3.1.0`):** 82 theorems/lemmas (`0 sorry`, [`10.5281/zenodo.24663045`](https://doi.org/10.5281/zenodo.24663045)).
  * **Sun Language (`gunes-dili` `v2.0`, `73` theorems), Werracle Fixed-Point (`41`), WerrScienceBridge (`34`), Single-Seed Procedural XOR (`29`, [`arXiv:2612.10752`](https://arxiv.org/abs/2612.10752)), Holomorphic Collatz (`20`, [`arXiv:2611.11641`](https://arxiv.org/abs/2611.11641)), Niemeier $A_8^3$ (`15`), WERRobotics Maritime Helm (`13`, `TR 2026/020266`), WerreduR (`7`) & `werr-pitch-tracker` (`4`):** All `0 sorry` · **External Axiom-Free References (Cited with Attribution):** [`richardsondx/lean-geometry-pde`](https://github.com/richardsondx/lean-geometry-pde) (659 MIT), [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) curated `PaperLib` core (630 Apache-2.0, `0 megatheorem`), [`OperatorPhoenix/lean4-standalone-proofs`](https://github.com/OperatorPhoenix/lean4-standalone-proofs) (289 Apache-2.0/CC-BY-4.0), and [`lexifina/lean-us-law`](https://github.com/lexifina/lean-us-law) (75 CC0-1.0) indexed in [`werr.lean_registry`](https://github.com/pCwOrM/werr) & [`hermes-verifiable-math`](https://github.com/pCwOrM/hermes-verifiable-math).
### 2. Curated Ecosystem Recognitions & Benchmark Evaluations
* **Merged Upstream Pull Requests:**
  * ✅ **[`wbierbower/awesome-physics#16`](https://github.com/wbierbower/awesome-physics/pull/16):** Featured in *Quantum Physics* for unitary Black Hole Page Curve simulation.
  * ✅ **[`34j/best-of-lean4#292`](https://github.com/34j/best-of-lean4/pull/292):** Indexed in the curated *Best of Lean 4* theorem proving directory.
  * ✅ **[`yh-yao/awesome-edge-ai-agents#13`](https://github.com/yh-yao/awesome-edge-ai-agents/pull/13) & [`#16`](https://github.com/yh-yao/awesome-edge-ai-agents/pull/16):** Featured for both `werr` / `answerr` and `WerreduR` edge reflex engines.
  * ✅ **[`MartinuzziFrancesco/awesome-scientific-machine-learning#9`](https://github.com/MartinuzziFrancesco/awesome-scientific-machine-learning/pull/9) & [`#10`](https://github.com/MartinuzziFrancesco/awesome-scientific-machine-learning/pull/10):** Featured under *Model Discovery*.
  * ✅ **[`meta-introspector/lean-workers-union#2`](https://github.com/meta-introspector/lean-workers-union/pull/2):** Registered verified member (`gap-lean4-port`).
  * ✅ **Jev Ecosystem & Agentic Benchmarks:** Listed with the **Author Verified** badge on [`boyuh/Awesome-Jev`](https://github.com/boyuh/Awesome-Jev) (ICT-CAS Survey, *WERR Map v3.0* · [`arXiv:2609.25498`](https://arxiv.org/abs/2609.25498)) & [`awesome-jev#69`](https://github.com/hellogumbo/awesome-jev/issues/69) / `madewithjev`; **100% (49/49)** on [WindTunnel WebMCP (`3.35 ms`, `constant-storage`)](https://github.com/nekuda-ai/WindTunnel/issues/25); **100% Tool Schema Adherence (`0.38 ms`)** on [Sierra Tau-Bench](https://github.com/sierra-research/tau-bench/issues/95); **23.74** on [JevBench v1.4.1 (`7.32 ms`)](https://github.com/fstandhartinger/jevbench/issues/10); **38.0× speedup** on [Jevenator 2](https://github.com/mmastrac/jevenator2/issues/1).

### 3. Sovereign On-Chain Deployments (`Werrium / $WERR`), Multi-Chain Testnets & Grant Pipelines
* **💎 Base L2 Mainnet (`Chain ID: 8453`) — Live & BaseScan Verified:**
  * **Werrium (`$WERR`) Token Contract:** [`0xFfa2c95b68B76af00FBD84295cBA5e5268a996d2`](https://basescan.org/address/0xFfa2c95b68B76af00FBD84295cBA5e5268a996d2) *(Fixed 1,000,000,000 supply, No-Mint, EIP-2612 Gasless Permit, `burnForATP` metabolic compute quota & `burnForReflex` on-chain decision sealing • [Optimism Superchain Token List PR #1391](https://github.com/ethereum-optimism/ethereum-optimism.github.io/pull/1391))*.
  * **Gnosis Safe 2/3 Multisig Treasury:** [`0x7CC5fd367e210F4678Bcfca054cbe0F87291E355`](https://basescan.org/address/0x7CC5fd367e210F4678Bcfca054cbe0F87291E355) (`949,501,000 WERR` locked).
  * **WerrTreasuryTimelock (Vesting & Cliff):** [`0x839A6d7E726D60EA2B587e793aE36342297e8C63`](https://basescan.org/address/0x839A6d7E726D60EA2B587e793aE36342297e8C63) (`40,000,000 WERR` locked).
  * **Aerodrome Finance DEX Liquidity Pools (Base Mainnet):** [`vAMM-WERR/USDC`](https://basescan.org/address/0xdA15b610f7De7A494CD1F7f80B6B73E8b34108A5) & [`vAMM-WERR/WETH`](https://basescan.org/address/0x53D7Ff2ef9B02860bf9F476602832f75594Bfa06).
* **🌐 Multi-Chain Testnets & Grant Tracks:**
  * **Starknet Foundation Seed Grant (*In Screening*):** Cairo 2.x / Sierra `WerracleTripodZMod9` (`single felt252` seed, `~1,420 Cairo steps`, Ekubo v2 LVR extension).
  * **Ethereum Sepolia Testnet (`Chain ID: 11155111`):** `Werrium ($WERR)` at [`0xe6ecc9575B4D52642c55FCf64E8E2d3baa6e6EF7`](https://sepolia.etherscan.io/address/0xe6ecc9575B4D52642c55FCf64E8E2d3baa6e6EF7) & `Werracle` live liquidation arbitrage telemetry.
  * **NEAR Aurora Testnet (`Chain ID: 1313161555`) & Bare-Metal EVM Node (`Chain ID: 4242`):** Live `Werracle.sol` & `WerracleFeeHook.sol` deployments ([`radar.werracle.com`](https://radar.werracle.com)).
  * **Active Research Proposals:** Flashbots MEV Research ([`FRP #205`](https://github.com/flashbots/mev-research/pull/205) & [`PR #206`](https://github.com/flashbots/mev-research/pull/206)), Morpho DAO (`MIP-81` OEV Observatory), Uniswap v4 / Unichain Hook Grants.


---

## 🔬 Ecosystem Lean 4 Proof Registry (`werr.lean_registry`)

`werr` ships an embedded, machine-checked registry of the Dagli Lab / WERR Lean 4 Science & Law Bridge corpus (`17 suites · 105 files · 1,642 original theorems/lemmas + 1,653 external axiom-free references = 3,295 searchable · 0 sorry`):

```python
from werr import (
    list_verified_suites,
    find_theorems,
    recommend_theorems_for_task,
    verify_zero_sorry_corpus,
)

suites = list_verified_suites()
matches = find_theorems("orbit", limit=10)
recs = recommend_theorems_for_task("maritime spoofing q16", repo_name="WERRobotics", limit=5)
status = verify_zero_sorry_corpus()  # {"total_verified_theorems": 1642, "total_searchable_theorems": 3295, ...}
```

See [docs/LEAN4_ECOSYSTEM_PROOFS.md](docs/LEAN4_ECOSYSTEM_PROOFS.md) for the full suite breakdown.

---

## ⚖️ License & Intellectual Property

* **Kaggle / Google Gemma 4 Competition Apache 2.0 Exception ([`gemma4_swe_agent/`](gemma4_swe_agent/)):** All code, declarative ADK YAML configurations, dual-process routing implementations, verification bridges, and tests inside [`gemma4_swe_agent/`](gemma4_swe_agent/), together with the Competition interfaces required to reproduce our **Google - The Gemma 4 Developer Agent Paper Track** submission ([DOI: `10.34740/kaggle/w/125932`](https://doi.org/10.34740/kaggle/w/125932)), are explicitly dual-licensed **without commercial use restriction** under the OSI-approved **[Apache License, Version 2.0](gemma4_swe_agent/LICENSE)** (see [`LICENSE`](LICENSE) Additional Use Grant Section 4).
* **Open-Science, Educational & Evaluation Use (Core Repository):** All remaining components of the Licensed Work (Werracle smart contracts, OEV/DeFi oracles, `answerr.me` SaaS, and general commercial deployments) remain free to run, inspect, benchmark, test, fork, and replicate for non-commercial research and personal evaluation under the **Business Source License 1.1 (BSL 1.1)** until `2030-01-01`.
* **Commercial Operations & Production Licensing:** Any commercial production use, hosted SaaS deployment, or proprietary redistribution requires a commercial license from the Licensor:
  * **Licensor:** `ITOUCH BİLİŞİM SİSTEMLERİ MÜHENDİSLİK DANIŞMANLIK SANAYİ VE TİCARET LİMİTED ŞİRKETİ` (`ITouch Systems` · Cukurova University Technopark, Adana, Türkiye).
  * **Scientific Co-Authors & Inventors:** Volkan Dagli (*Middle East Technical University*), Dr. Zerrin Dagli (*Toros University — Academic Advisor, Co-Author & Co-Inventor*), Daghan Dagli (*Toros University — Co-Author & Co-Inventor*).
  * **Chain of Title & Assignment:** The scientific co-authors have irrevocably assigned administrative and IP management authority to Volkan Dagli, who has transferred exclusive global commercial licensing and operational rights to ITouch Systems.
  * **Trademarks:** `WERR™`, `Werracle™`, `answerr™`, and `WerrSoma™` are trademarks owned exclusively by ITouch Systems.
  * **Patent Applications:** TÜRKPATENT **TR 2026/016285** & **TR 2026/016633**.
  * **Inquiries:** `contact@werracle.com` · `ask@answerr.me`

---

<div align="center">
  <sub>Developed by ITouch Systems · Cukurova University Technopark, Adana, Turkey</sub><br>
  <sub>Copyright &copy; 2026 ITouch Bilişim Sistemleri Ltd. Şti. All rights reserved.</sub>
</div>
