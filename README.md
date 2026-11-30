# Multilingual LLM Evaluation & The Indic Token Tax
### Comparative Analysis of Subword Tokenizers, Cross-Lingual Semantic Retrieval, & Economic Disparities in Indic Language Pipelines
**Case Study 85 — LLM & Multilingual Natural Language Processing Course Project**  
**Institution:** Stonebridge Engineering College — Research Repository  
**Interactive Colab Notebook:** [Google Colab Link](https://colab.research.google.com/drive/1dwSxuGSHwO1t9HedjU5-ZbxrldAT24oa?usp=sharing)

---

## 📌 Project Overview
This repository provides an end-to-end empirical evaluation harness investigating structural inequities in multilingual Large Language Models (LLMs) when applied to low-resource Indian languages (**Hindi**, **Bengali**, and **Tamil** vs. an **English** baseline).

The project rigorously benchmarks:
1. **Subword Tokenizer Representation:** BPE (`cl100k_base`), SentencePiece (`xlm-roberta-base`), and WordPiece (`bert-base-multilingual-cased`).
2. **Economic Viability ("The Indic Token Tax"):** Cost modeling across 50,000 monthly queries at standard commercial API pricing.
3. **Cross-Lingual Embedding Retrieval:** Comparative evaluation of `paraphrase-multilingual-MiniLM-L12-v2` versus `multilingual-e5-small`.
4. **UTF-8 Byte Fragmentation:** Low-level byte buffer inspection of worst-case Indic sentences under BPE.

---

## 📂 Repository Structure
```text
LLM-mini_project/
├── data/
│   └── dataset.csv                     # 30 parallel queries across 3 administrative intents
├── results/
│   ├── token_metrics.csv               # Measured token counts, characters/token, token premiums
│   ├── cost_metrics.csv                # Monthly inference cost projections in USD and INR
│   ├── embedding_eval_metrics.csv      # Cross-lingual retrieval similarities and accuracy
│   ├── byte_fragmentation_summary.csv  # Top-5 worst BPE token fragmentation case study
│   ├── chart1_token_premium.png        # Bar chart comparing token premium across tokenizers
│   └── chart2_similarity_distribution.png # Distribution of parallel vs unrelated similarities
├── llm_project.ipynb                   # Original Google Colab evaluation notebook
├── data_generator.py                   # Script to generate the parallel administrative dataset
├── tokenizer_benchmark.py              # Evaluates BPE, SentencePiece, and WordPiece tokenizers
├── cost_model.py                       # Computes Indic Token Tax and financial models
├── embedding_eval.py                   # Evaluates cross-lingual dense vector retrieval
├── byte_fragmentation.py               # Dissects raw UTF-8 byte buffers of BPE tokens
├── evaluate.py                         # Master evaluation runner (executes all 5 stages)
├── app.py                              # Interactive Streamlit demonstration dashboard
├── generate_pdf_report.py              # Compiles the 10-page A5 PDF technical evaluation report
├── Project_Report.pdf                  # Complete 10-page technical evaluation report (PDF)
├── REPORT.md                           # Complete markdown report
├── README.md                           # Project documentation
└── requirements.txt                    # Python dependencies
```

---

## 🚀 Quickstart & Execution

### 1. Installation
Clone the repository and install required packages:
```bash
pip install -r requirements.txt
```

### 2. Run Comprehensive Master Benchmark Suite
To execute the complete 5-stage benchmark suite:
```bash
python evaluate.py
```
This generates all summary tables and comparison figures in `results/`.

### 3. Launch Interactive Streamlit Demonstration Dashboard
To interactively explore tokenization, live cost calculations, and cross-lingual search:
```bash
streamlit run app.py
```

### 4. Rebuild the Technical Report PDF
To re-render the 10-page A5 PDF report:
```bash
python generate_pdf_report.py
```

---

## 📊 Summary of Key Empirical Findings
* **Token Inflation:** BPE (`cl100k`) expands Hindi by **5.03x**, Bengali by **5.94x**, and Tamil by **7.40x** (up to **9.40x**), while SentencePiece (`xlm-roberta-base`) maintains parity (**1.18x–1.28x**).
* **Indic Token Tax:** In a 50,000 query/month deployment, Tamil costs **$9.85/mo** (+630% surcharge / +₹714.35) under BPE versus **$1.35/mo** for English. Under SentencePiece, Tamil is just **$1.98/mo**.
* **Vector Space Collapse:** `MiniLM-Multilingual` exhibits negative cross-lingual separation margins (**-0.256** Bengali, **-0.489** Tamil) and drops to **36.7%** Rank-1 accuracy. `multilingual-e5-small` maintains positive margins and achieves **93.3%–100%** Rank-1 accuracy.
* **Byte Fragmentation:** Top-5 Tamil sentences in BPE consist of **86.7% to 94.3%** broken UTF-8 byte fragments, causing a **~55x** self-attention FLOPs explosion.
