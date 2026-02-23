# deep_learning

Author: Guanlin Shang  
Institution: Tsinghua University  
Started: 2026-02  

---

## 📌 About This Repository

This repository records my structured learning journey in deep learning.

The goal is not to build a production-ready framework,
but to deeply understand:

- Mathematical foundations
- Algorithm implementation from scratch
- Computational efficiency
- Experimental design and benchmarking

Each module represents a learning milestone.

---

## 📂 Stage 0 — Computational Foundations

### 🔹 Vectorization vs Loop Benchmark

File: `benchmark_vectorization.py`

#### Objective

To understand why vectorized computation is essential in deep learning.

#### Experiment Design

- Compare NumPy vectorized dot product vs Python loop
- Test multiple input scales
- Repeat experiments for stability
- Measure runtime growth

#### Key Insight

Vectorized operations are significantly faster because:
- They avoid Python-level loops
- They leverage low-level memory efficiency

This experiment builds the foundation for:
- Logistic Regression
- Neural Networks
- Backpropagation
- GPU-based computation

---

## 🔜 Next Learning Stages

Planned:

- Stage 1 — Logistic Regression from scratch
- Stage 2 — Backpropagation derivation
- Stage 3 — Multi-layer neural networks
- Stage 4 — PyTorch implementation comparison

---

## 🤖 AI Assistance Disclosure

This repository was partially developed with the assistance of AI-based coding tools.

AI tools were used to:
- Help structure code
- Improve documentation clarity

All algorithmic understanding, implementation verification,
and experimental reasoning were conducted independently by the author.

The author takes full responsibility for the content.

---

## 📜 License

MIT License
