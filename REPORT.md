# Technical Evaluation Report: Multilingual Tokenization Efficiency, Cross-Lingual Alignment, & the Indic Token Tax
**Course:** LLM & Multilingual Natural Language Processing — Case Study 85  
**Institution:** Stonebridge Engineering College — Research Repository  
**Topic:** Comparative Analysis of Multilingual Tokenizers, Cross-Lingual Semantic Retrieval, & Indic Token Economics  
**Date:** Academic Year 2025–2026  
**Interactive Colab Notebook:** [https://colab.research.google.com/drive/1dwSxuGSHwO1t9HedjU5-ZbxrldAT24oa?usp=sharing](https://colab.research.google.com/drive/1dwSxuGSHwO1t9HedjU5-ZbxrldAT24oa?usp=sharing)

---

## Executive Summary
This empirical evaluation investigates the structural inequities and architectural trade-offs inherent in deploying Large Language Models (LLMs) and dense semantic retrieval systems across non-Latin, morphologically rich languages. While modern foundational models are marketed as universally multilingual, standard subword tokenization algorithms and embedding spaces exhibit severe token inflation, representation fragmentation, and semantic manifold collapse when applied to low-resource Indian languages.

To quantify these phenomena, we constructed an end-to-end benchmarking harness evaluating 30 parallel administrative queries across four languages: **English (en)**, **Hindi (hi)**, **Bengali (bn)**, and **Tamil (ta)** across three institutional citizen-service intents (*Scheme enquiry*, *Status complaint*, and *Office lookup*).

### Primary Empirical Findings:
1. **Severe Subword Inefficiency (The Indic Token Tax):** Byte-Pair Encoding (`cl100k_base` / OpenAI GPT-4) imposes catastrophic token penalties on Indic scripts, averaging **5.03x** for Hindi, **5.94x** for Bengali, and **7.40x** (up to **9.40x**) for Tamil relative to English. In stark contrast, SentencePiece with a multilingual unigram vocabulary (`xlm-roberta-base`) maintains near-parity at **1.18x–1.28x**.
2. **Compounded Economic Surcharges:** Financial simulation of 50,000 monthly queries at standard inference pricing ($2.50 per 1M tokens) reveals a **630% cost surcharge** for Tamil queries under BPE ($9.85/month vs. $1.35/month for English). This represents a direct economic barrier for regional public services.
3. **Catastrophic Cross-Lingual Embedding Collapse:** Comparing `paraphrase-multilingual-MiniLM-L12-v2` against `multilingual-e5-small` demonstrates that MiniLM completely breaks down on Bengali and Tamil, exhibiting **negative cross-lingual separation margins** (-0.256 and -0.489) and abysmal Rank-1 retrieval accuracies of **56.7%** and **36.7%** due to anisotropic clustering. `multilingual-e5-small` cleanly resolves this, attaining **100.0%** Rank-1 accuracy in Hindi and Bengali, and **93.3%** in Tamil.
4. **Byte-Fallback Fragmentation Root Cause:** Low-level inspection of raw token byte buffers reveals that up to **94.3%** of generated tokens in BPE for Indic text are invalid UTF-8 byte fragments, causing acute attention budget exhaustion ($O(L^2)$) and effective context window collapse.

---

## 1. Experimental Dataset & Evaluation Methodology
### 1.1 Parallel Corpus Architecture
To ensure ecological validity, the benchmark dataset was curated around real-world citizen interactions with public sector e-governance systems in India. The corpus contains 30 unique intents distributed evenly across three operational domains:
- **Scheme enquiry (P1–P10):** Citizen questions regarding eligibility, documentation, and application procedures for welfare programs (e.g., crop insurance, solar pumping subsidies, organic farming training).
- **Status complaint (P11–P20):** Citizen grievances regarding delayed subsidies, partial disbursements, rejected claims, and biometric verification failures.
- **Office lookup (P21–P30):** Queries locating physical administrative centers, authorized officers, grievance cells, and document verification counters.

Each intent is formulated in parallel across four distinct languages:
- **English (en):** Latin alphabet, reference baseline.
- **Hindi (hi):** Devanagari script, Indo-Aryan branch (~600M speakers).
- **Bengali (bn):** Bengali-Assamese script, Eastern Indo-Aryan branch (~300M speakers).
- **Tamil (ta):** Tamil script, Southern Dravidian family (~85M speakers).

### 1.2 Quantitative Formulation of Metrics
For each sentence $s_{i,l}$ ($i \in \{1..30\}$, $l \in \{\text{en}, \text{hi}, \text{bn}, \text{ta}\}$) and tokenizer $T$:
- **Token Count:** $N(s_{i,l}, T) = |T(s_{i,l})|$
- **Characters-per-Token:** $C/T = \text{len}(s_{i,l}) / N(s_{i,l}, T)$
- **Bytes-per-Token:** $B/T = \text{len}(\text{encode}_{\text{utf8}}(s_{i,l})) / N(s_{i,l}, T)$
- **Token Premium:** $\text{TP}(s_{i,l}, T) = N(s_{i,l}, T) / N(s_{i,\text{en}}, T)$
- **Cosine Similarity:** $S(\mathbf{u}, \mathbf{v}) = \frac{\mathbf{u} \cdot \mathbf{v}}{\|\mathbf{u}\|_2 \|\mathbf{v}\|_2}$
- **Cross-Lingual Separation Margin:** $\Delta = \bar{S}_{\text{parallel}} - \bar{S}_{\text{unrelated}}$

---

## 2. Tokenizer Architecture & Inefficiency Benchmarking
### 2.1 Theoretical Foundations of Tested Subword Tokenizers
- **Byte-Pair Encoding (BPE, `cl100k_base`):** Used by OpenAI GPT-3.5 and GPT-4 ($V \approx 100,000$). BPE begins with individual UTF-8 bytes and iteratively merges the most frequent adjacent pairs. Because the training corpus is overwhelmingly English, Indic character sequences rarely achieve sufficient merge frequency and fall back to single/double-byte tokens.
- **SentencePiece Unigram (`xlm-roberta-base`):** Implements a vocabulary of $V = 250,000$ trained over 100 languages with multinomial corpus weighting. Rather than greedy bottom-up merging, Unigram LM iteratively prunes subwords that minimize corpus perplexity increase. Its vocabulary includes full Indic syllables and consonant-vowel ligatures.
- **WordPiece (`bert-base-multilingual-cased` / mBERT):** Employs a vocabulary of $V \approx 119,547$. Merges subwords based on maximizing mutual information. While superior to BPE, its smaller vocabulary size restricts full syllabic coverage for Dravidian languages.

### 2.2 Measured Empirical Tokenization Metrics Table
| Tokenizer | Language | Avg Tokens | Avg Chars/Tok | Avg Bytes/Tok | Avg Token Premium |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **BPE (cl100k)** | English | 10.77 | 5.19 | 5.19 | **1.00x** (Baseline) |
| BPE (cl100k) | Hindi | 53.53 | 1.01 | 2.64 | **5.03x** |
| BPE (cl100k) | Bengali | 63.77 | 0.81 | 2.18 | **5.94x** |
| BPE (cl100k) | Tamil | 78.80 | 0.73 | 2.01 | **7.40x** |
| **SentencePiece (XLM-R)** | English | 13.00 | 4.31 | 4.31 | **1.00x** (Baseline) |
| SentencePiece (XLM-R) | Hindi | 15.23 | 3.59 | 9.41 | **1.18x** |
| SentencePiece (XLM-R) | Bengali | 16.70 | 3.16 | 8.49 | **1.28x** |
| SentencePiece (XLM-R) | Tamil | 15.80 | 3.67 | 10.11 | **1.23x** |
| **WordPiece (mBERT)** | English | 12.27 | 4.59 | 4.59 | **1.00x** (Baseline) |
| WordPiece (mBERT) | Hindi | 24.10 | 2.25 | 5.88 | 1.99x |
| WordPiece (mBERT) | Bengali | 25.60 | 2.03 | 5.45 | 2.11x |
| WordPiece (mBERT) | Tamil | 25.60 | 2.26 | 6.23 | 2.12x |

### 2.3 Detailed Inefficiency Analysis
- **Compression Inversion in BPE:** In English, BPE averages 5.19 characters per token. In Tamil, characters-per-token plummets to **0.73**, and in Bengali to **0.81**. When $C/T < 1.0$, the tokenizer actively fragments single unicode characters across multiple token IDs!
- **Bytes-per-Token Compression:** Under SentencePiece (XLM-R), Bytes-per-token reaches **10.11** for Tamil and **9.41** for Hindi, indicating each token encapsulates full multi-byte syllable blocks. In BPE, bytes-per-token collapses to **2.01**, proving near-total fallback to raw byte buffers.

![Figure 1: Token Premium relative to English](results/chart1_token_premium.png)

---

## 3. Financial Modeling & Economic Viability: "The Indic Token Tax"
### 3.1 Cost Simulation Framework
In commercial LLM deployments, billing is strictly denominated in tokens consumed:
$$C_{\text{monthly}} = \left( \frac{\bar{N}_{\text{tok}} \times Q}{1,000,000} \right) \times P_{\text{1M}}$$
Where $Q = 50,000$ monthly queries, $P_{\text{1M}} = \$2.50$ per 1M tokens, and Exchange Rate $= 84.00 \text{ INR/USD}$.

### 3.2 Measured Monthly Cost Comparison Table
| Tokenizer | Language | Avg Tok | Monthly Tokens | Cost (USD) | Extra vs EN ($) | Extra vs EN (₹) | Surcharge % |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **BPE (cl100k)** | English | 10.77 | 538,333 | **$1.35** | $0.00 | ₹0.00 | **Baseline** |
| BPE (cl100k) | Hindi | 53.53 | 2,676,667 | $6.69 | +$5.35 | +₹449.05 | **+396%** |
| BPE (cl100k) | Bengali | 63.77 | 3,188,333 | $7.97 | +$6.62 | +₹556.50 | **+490%** |
| BPE (cl100k) | Tamil | 78.80 | 3,940,000 | **$9.85** | **+$8.50** | **+₹714.35** | **+630%** |
| **SentencePiece** | English | 13.00 | 650,000 | $1.62 | $0.00 | ₹0.00 | **Baseline** |
| SentencePiece | Hindi | 15.23 | 761,667 | $1.90 | +$0.28 | +₹23.45 | **+17%** |
| SentencePiece | Bengali | 16.70 | 835,000 | $2.09 | +$0.46 | +₹38.85 | **+28%** |
| SentencePiece | Tamil | 15.80 | 790,000 | $1.98 | +$0.35 | +₹29.40 | **+22%** |
| **WordPiece** | English | 12.27 | 613,333 | $1.53 | $0.00 | ₹0.00 | **Baseline** |
| WordPiece | Hindi | 24.10 | 1,205,000 | $3.01 | +$1.48 | +₹124.25 | +97% |
| WordPiece | Bengali | 25.60 | 1,280,000 | $3.20 | +$1.67 | +₹140.00 | +109% |
| WordPiece | Tamil | 25.60 | 1,280,000 | $3.20 | +$1.67 | +₹140.00 | +109% |

---

## 4. Cross-Lingual Embedding Alignment & Semantic Retrieval
### 4.1 Candidate Embedding Architectures
- **`paraphrase-multilingual-MiniLM-L12-v2`:** 384 dimensions, 12 layers, 117M parameters. Derived from XLM-RoBERTa, fine-tuned on parallel translation pairs using mean-pooling.
- **`multilingual-e5-small`:** 384 dimensions, 12 layers, 117M parameters. Pre-trained on 1B+ multilingual text pairs with weak supervision and contrastive instruction fine-tuning (`query: ` / `passage: ` prefixes).

### 4.2 Empirical Retrieval Performance Benchmark
| Model | Language | Avg Parallel Sim (vs EN) | Avg Unrelated Sim (Within Lang) | Margin (Parallel - Unrelated) | Rank-1 Acc (%) | Rank-3 Acc (%) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **MiniLM-Multilingual** | Hindi | 0.842 | 0.246 | **+0.597** | **100.0%** | **100.0%** |
| MiniLM-Multilingual | Bengali | 0.339 | 0.594 | **-0.256** | **56.7%** | **76.7%** |
| MiniLM-Multilingual | Tamil | 0.292 | 0.781 | **-0.489** | **36.7%** | **60.0%** |
| **Multilingual-E5-Small** | Hindi | 0.888 | 0.780 | **+0.109** | **100.0%** | **100.0%** |
| Multilingual-E5-Small | Bengali | 0.875 | 0.790 | **+0.085** | **100.0%** | **100.0%** |
| Multilingual-E5-Small | Tamil | 0.874 | 0.810 | **+0.065** | **93.3%** | **96.7%** |

![Figure 2: Distribution of Parallel vs. Unrelated Cosine Similarities](results/chart2_similarity_distribution.png)

### 4.3 The "Hubness" Problem & Script Anisotropy
In MiniLM's latent embedding space, vectors for Dravidian and Eastern Indo-Aryan sentences are clustered together in a narrow cone governed by script-level token embeddings rather than semantic intent. Two completely unrelated Tamil sentences yield a high cosine similarity of **0.781** simply because both are written in Tamil script. Conversely, the true English translation pair yields only **0.292**, causing complete retrieval breakdown.

---

## 5. Root-Cause Investigation: UTF-8 Byte Fragmentation in BPE
### 5.1 Unicode Representation & Byte Encoding
- **ASCII / English:** 1 byte (`0x00` to `0x7F`).
- **Indic Unicode Blocks:** Devanagari (`U+0900`–`U+097F`), Bengali (`U+0980`–`U+09FF`), and Tamil (`U+0B80`–`U+0BFF`) require **3 bytes** per character in UTF-8 (`0xE0 0xXX 0xXX`).
Lacking merged Indic subword tokens, BPE falls back to emitting raw, broken single-byte fragments.

### 5.2 Top-5 Worst Fragmented Sentences in BPE
| Rank & ID | Language | BPE Tok | XLM-R Tok | Token Premium | Broken UTF-8 Fragments | Fragment % |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **#1 \| P26** | Tamil | 94 | 21 | **9.40x** | 88 / 94 | **93.6%** |
| **#2 \| P16** | Tamil | 112 | 19 | **9.33x** | 104 / 112 | **92.9%** |
| **#3 \| P30** | Tamil | 84 | 13 | **9.33x** | 78 / 84 | **92.9%** |
| **#4 \| P11** | Tamil | 90 | 20 | **9.00x** | 78 / 90 | **86.7%** |
| **#5 \| P17** | Tamil | 106 | 20 | **8.83x** | 100 / 106 | **94.3%** |

### 5.3 Raw Byte Buffer Trace (Case Study P26)
```python
# Raw Byte Buffer emitted by BPE (cl100k) for P26:
First 12 tokens: [b'\xe0\xae', b'\xaa', b'\xe0\xae', b'\xaf', b'\xe0\xae\xbf\xe0\xae', b'\xb0', b'\xe0\xaf\x8d', b' \xe0\xae', b'\x95', b'\xe0\xae', b'\x9f', b'\xe0\xae']
# -> Broken UTF-8 byte fragments: 88 / 94 (93.6% of tokens fail unicode decoding!)

# Native Syllabic Tokens emitted by SentencePiece (XLM-R) for P26:
First 12 tokens: [' ப', 'யி', 'ர்', ' கட', 'னு', 'க்கான', ' நில', ' உரிமை', ' ஆவண', 'ங்களை', ' எந்த', ' க']
# -> Intact morphemic and syllabic subwords; 0% byte fallback.
```

### 5.4 Architectural Impact on Transformer Self-Attention
1. **Quadratic Attention FLOPs Explosion:** Self-attention scales quadratically with sequence length: $O(L^2 \cdot d)$. Expanding token count by 7.4x expands attention computation by $(7.4)^2 \approx \mathbf{54.8\times}$!
2. **Context Window Starvation:** An 8,192-token context window holds ~6,200 English words, but chokes down to fewer than **850 words** in Tamil.
3. **Degraded Reasoning & Chain-of-Thought:** Autoregressive transformers predict characters byte-by-byte, exhausting token budgets prematurely.

---

## 6. Production Architectural Recommendations
- **Rule 1 (Tokenizer Selection):** Strictly reject raw BPE tokenizers for Indic interfaces. Mandate tokenizers trained with multilingual unigram vocabularies (e.g., XLM-RoBERTa, Gemma-2, Sarvam/Airavata).
- **Rule 2 (Embedding Architecture):** Never deploy `MiniLM-Multilingual` for cross-lingual Dravidian or Eastern Indo-Aryan retrieval without explicit re-alignment fine-tuning. Mandate contrastive models such as `multilingual-e5-small` or `BGE-M3`.
- **Rule 3 (Asymmetric Translation-Assisted RAG):** In enterprise environments constrained to BPE-based proprietary LLM APIs, implement an edge-translation layer: translate Indic queries to English prior to vector search and LLM synthesis, reducing API costs by up to 73%.
- **Rule 4 (Dynamic Inference Pricing):** Public sector AI gateways must normalize token quotas across languages to avoid economically penalizing regional-language citizens.

---

## 7. Summary of Architectural Takeaways for Viva
1. **What is the "Indic Token Tax" and what causes it mechanically?**  
   *Answer:* The structural inflation in token count (5x–9.4x) suffered by Indic scripts in Latin-centric tokenizers like BPE (cl100k). It is caused by the absence of multi-byte merge rules in the BPE vocabulary for 3-byte UTF-8 Indic characters, forcing the tokenizer to emit raw single-byte fragments.
2. **Why does MiniLM fail on Bengali and Tamil while succeeding on Hindi?**  
   *Answer:* MiniLM was fine-tuned primarily on high-resource parallel corpora (Hindi, European languages) and under-represents Dravidian and Eastern Indo-Aryan languages. In its latent space, Bengali and Tamil suffer from geometric anisotropy (the "Hubness" problem), where vectors cluster based on script rather than semantic intent, yielding negative separation margins (-0.256 and -0.489).
3. **Why does SentencePiece (XLM-R) achieve near-parity across languages?**  
   *Answer:* SentencePiece uses a 250,000-token Unigram Language Model vocabulary trained on balanced multi-corpus data. It recognizes complete multi-byte characters and syllabic conjuncts as single tokens, resulting in a flat 1.18x–1.28x token premium.
4. **What does a negative cross-lingual margin indicate mathematically?**  
   *Answer:* A negative margin ($\Delta = S_{\text{parallel}} - S_{\text{unrelated}} < 0$) means that unrelated queries within the same script have higher cosine similarity than true parallel translations in English. This guarantees false positive retrieval and ranking failures in cross-lingual search.
5. **Beyond pricing, how does token inflation degrade model capability?**  
   *Answer:* It increases transformer self-attention compute by $O(L^2)$ (up to 55x), inflates Key-Value cache memory consumption by 7.4x, chokes effective context window capacity by ~85%, and impairs chain-of-thought reasoning depth.

---

**Interactive Colab Notebook Link:** [https://colab.research.google.com/drive/1dwSxuGSHwO1t9HedjU5-ZbxrldAT24oa?usp=sharing](https://colab.research.google.com/drive/1dwSxuGSHwO1t9HedjU5-ZbxrldAT24oa?usp=sharing)
