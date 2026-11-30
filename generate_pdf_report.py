import fitz

html_content = r"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  @page {
    size: 148mm 210mm;
    margin: 11mm 12mm 11mm 12mm;
  }
  body {
    font-family: sans-serif;
    font-size: 9.6pt;
    line-height: 1.38;
    color: #111111;
    margin: 0;
    padding: 0;
  }
  h1 {
    font-size: 16.5pt;
    line-height: 1.2;
    margin: 0 0 6px 0;
    font-weight: bold;
    color: #0d2137;
  }
  .meta-box {
    margin: 4px 0 8px 0;
    padding: 6px 8px;
    background-color: #f6f8fa;
    border-left: 3.5px solid #1a56db;
    font-size: 8.1pt;
    line-height: 1.4;
  }
  .meta-box strong {
    color: #0d2137;
  }
  hr {
    border: none;
    border-top: 1px solid #c0c0c0;
    margin: 7px 0 9px 0;
  }
  h2 {
    font-size: 11.8pt;
    line-height: 1.24;
    margin: 10px 0 5px 0;
    font-weight: bold;
    color: #0d2137;
    border-bottom: 1px solid #d0d7de;
    padding-bottom: 2px;
  }
  h3 {
    font-size: 9.6pt;
    line-height: 1.24;
    margin: 8px 0 3.5px 0;
    font-weight: bold;
    color: #1f2937;
  }
  h4 {
    font-size: 8.7pt;
    line-height: 1.24;
    margin: 6px 0 2.5px 0;
    font-weight: bold;
    color: #374151;
  }
  p {
    margin: 0 0 5px 0;
    text-align: justify;
  }
  ul, ol {
    margin: 2px 0 6px 15px;
    padding: 0;
  }
  li {
    margin-bottom: 3px;
    line-height: 1.32;
  }
  table {
    width: 100%;
    border-collapse: collapse;
    margin: 5px 0 7px 0;
    font-size: 7.15pt;
    line-height: 1.2;
  }
  th, td {
    border: 1px solid #d0d7de;
    padding: 3.2px 4.5px;
    text-align: left;
  }
  th {
    background-color: #f1f4f8;
    font-weight: bold;
    color: #0d2137;
  }
  tr:nth-child(even) td {
    background-color: #fbfcfd;
  }
  .caption {
    font-size: 7.1pt;
    font-style: italic;
    color: #4b5563;
    margin-top: 2px;
    margin-bottom: 5px;
    text-align: center;
  }
  pre {
    font-family: monospace;
    font-size: 6.6pt;
    line-height: 1.2;
    background-color: #f6f8fa;
    border: 1px solid #e1e4e8;
    border-radius: 3px;
    padding: 4.5px 6px;
    margin: 4px 0 6px 0;
    white-space: pre-wrap;
    word-break: break-all;
  }
  code {
    font-family: monospace;
    font-size: 7.5pt;
    background-color: #f1f3f5;
    padding: 1px 2.5px;
    border-radius: 2px;
  }
  .callout {
    background-color: #f0f7ff;
    border-left: 3px solid #1a56db;
    padding: 5px 7px;
    margin: 6px 0;
    font-size: 8.0pt;
    line-height: 1.3;
  }
  .callout-title {
    font-weight: bold;
    color: #1a56db;
    margin-bottom: 2px;
  }
  .img-container {
    text-align: center;
    margin: 6px 0;
  }
  img {
    max-width: 100%;
    height: auto;
  }
  .highlight-red {
    color: #b91c1c;
    font-weight: bold;
  }
  .highlight-green {
    color: #15803d;
    font-weight: bold;
  }
  a {
    color: #1a56db;
    text-decoration: underline;
  }
</style>
</head>
<body>

<!-- HEADER -->
<h1>Technical Evaluation Report:<br>Multilingual Tokenization Efficiency, Cross-Lingual Alignment, &amp; the Indic Token Tax</h1>

<div class="meta-box">
  <strong>Course:</strong> LLM &amp; Multilingual Natural Language Processing — Case Study 85<br>
  <strong>Institution:</strong> Stonebridge Engineering College — Research Repository<br>
  <strong>Topic:</strong> Comparative Analysis of Multilingual Tokenizers, Cross-Lingual Semantic Retrieval, &amp; Indic Token Economics<br>
  <strong>Date:</strong> Academic Year 2025–2026<br>
  <strong>Interactive Colab Notebook:</strong> <a href="https://colab.research.google.com/drive/1dwSxuGSHwO1t9HedjU5-ZbxrldAT24oa?usp=sharing">https://colab.research.google.com/drive/1dwSxuGSHwO1t9HedjU5-ZbxrldAT24oa?usp=sharing</a>
</div>

<hr>

<h2>Executive Summary</h2>
<p>
This technical report documents the experimental design, quantitative benchmarking, and architectural analysis of multilingual Large Language Model (LLM) pipelines when deployed across Indian languages. As conversational AI and Retrieval-Augmented Generation (RAG) assistants are increasingly integrated into public-facing digital services—such as agricultural advisory portals, fisheries licensing desks, and welfare grievance systems—they must reliably serve citizens in regional scripts rather than assuming English fluency. However, while modern foundational models and dense encoders are marketed as broadly multilingual, standard subword tokenization algorithms and embedding vector spaces frequently exhibit severe structural disparities on non-Latin scripts.
</p>
<p>
Specifically, our investigation isolates failures across two distinct architectural layers of a multilingual AI stack:
</p>
<ol>
  <li><strong>The Lexical / Tokenizer Layer:</strong> How raw UTF-8 text is segmented into discrete token IDs before entering a Transformer. When a tokenizer's merge vocabulary is dominated by Latin-script data, non-Latin scripts experience acute token inflation—referred to as the <em>"Indic Token Tax"</em>—alongside byte-level fragmentation, inflated API inference billing, quadratic attention overhead, and rapid context window exhaustion.</li>
  <li><strong>The Semantic / Embedding Layer:</strong> How a dense sentence encoder maps parallel meanings across languages into a shared geometric vector space. When an embedding model fails to establish strong cross-lingual bridges for lower-resource scripts, queries cluster by surface script identity rather than semantic intent, causing cross-lingual search and FAQ matching to collapse.</li>
</ol>
<p>
To measure both layers under controlled, reproducible conditions, we evaluated a 30-query parallel citizen-service benchmark across four languages: <strong>English (en)</strong>, <strong>Hindi (hi)</strong>, <strong>Bengali (bn)</strong>, and <strong>Tamil (ta)</strong>, spanning three operational intents: <em>Scheme enquiry</em>, <em>Status complaint</em>, and <em>Office lookup</em>.
</p>
<p>
Our empirical pipeline spans four integrated analytical stages:
</p>
<ol>
  <li><strong>Subword Tokenizer Benchmarking:</strong> Head-to-head evaluation of Byte-Pair Encoding (<code>cl100k_base</code> / OpenAI), SentencePiece Unigram LM (<code>xlm-roberta-base</code>), and WordPiece (<code>bert-base-multilingual-cased</code> / mBERT).</li>
  <li><strong>Financial Cost Modeling:</strong> Monthly inference cost simulation across 50,000 queries at $2.50 per 1M tokens (converted to INR at ₹84.0/USD) to quantify the economic surcharge imposed on regional-language deployments.</li>
  <li><strong>Cross-Lingual Dense Vector Retrieval:</strong> Quantitative comparison between <code>paraphrase-multilingual-MiniLM-L12-v2</code> and <code>intfloat/multilingual-e5-small</code> using $L_2$-normalized cosine similarity, separation margins, and Rank-1 / Rank-3 retrieval accuracies.</li>
  <li><strong>UTF-8 Byte-Fallback Decomposition:</strong> Low-level inspection of token byte buffers to expose why BPE shatters Indic characters into invalid UTF-8 fragments and how that degrades downstream Transformer execution.</li>
</ol>
<p>
Key empirical conclusions established by our experiments include:
</p>
<ul>
  <li><strong>Extreme Token Inflation under BPE:</strong> Relative to the English baseline (10.77 tokens/sentence), BPE <code>cl100k_base</code> expands Hindi by <strong>5.03x</strong> (53.53 tokens), Bengali by <strong>5.94x</strong> (63.77 tokens), and Tamil by <strong>7.40x</strong> (78.80 tokens), peaking at <strong>9.40x</strong> on individual queries. By contrast, SentencePiece (<code>xlm-roberta-base</code>) maintains near-parity at <strong>1.18x–1.28x</strong>.</li>
  <li><strong>Compounded Economic Surcharges:</strong> At 50,000 queries/month, Tamil input tokenization costs $9.85/month under BPE versus $1.35/month for English—a <strong>630% surcharge</strong> (+₹714.35/month). Under SentencePiece, Tamil costs only $1.98/month (+₹29.40 over English).</li>
  <li><strong>Catastrophic Cross-Lingual Collapse in MiniLM:</strong> While performing well on Hindi (Rank-1 accuracy 100.0%, margin +0.597), <code>MiniLM-Multilingual</code> collapses on Bengali (Rank-1 accuracy <strong>56.7%</strong>, margin <strong>-0.256</strong>) and Tamil (Rank-1 accuracy <strong>36.7%</strong>, margin <strong>-0.489</strong>), meaning unrelated within-language queries score higher than true English translations. <code>Multilingual-E5-Small</code> restores positive separation margins (+0.065 to +0.109) and achieves <strong>100.0%</strong> Rank-1 accuracy in Hindi and Bengali and <strong>93.3%</strong> in Tamil.</li>
  <li><strong>Byte-Level Token Fragmentation:</strong> Across the five most inflated Tamil queries in BPE, <strong>86.7% to 94.3%</strong> of all emitted tokens are incomplete UTF-8 byte fragments rather than valid Unicode characters, magnifying self-attention FLOPs by roughly <strong>54.8x</strong> and shrinking effective context windows by ~85%.</li>
</ul>

<hr>

<h2>1. Experimental Dataset &amp; Evaluation Methodology</h2>
<h3>1.1 Motivation for Controlled Parallel Benchmarking</h3>
<p>
Evaluating multilingual NLP models on unrelated corpora (e.g., comparing English news articles against Tamil social media posts) introduces confounding variables such as sentence length, syntactic complexity, and domain vocabulary. To eliminate these confounders, this project adopts a <strong>strictly parallel corpus design</strong>: every query expresses the exact same administrative intent across all four languages. Consequently, any observed divergence in token counts, financial cost, or embedding similarity is directly attributable to script encoding, tokenizer vocabulary coverage, and cross-lingual representation quality.
</p>

<h3>1.2 Citizen-Service Parallel Corpus Architecture</h3>
<p>
The benchmark corpus (<code>dataset.csv</code>, shape 30 × 6) models real-world citizen inquiries directed toward Indian agricultural, fisheries, and rural welfare service desks. The 30 parallel items (<code>P1</code>–<code>P30</code>) are balanced evenly across three operational intent categories (10 queries per intent):
</p>
<ul>
  <li><strong>Scheme enquiry (10 queries):</strong> Informational requests covering eligibility rules, required paperwork, and application workflows for welfare schemes such as crop insurance, solar irrigation subsidies, Kisan Credit Cards, and organic farming certification.</li>
  <li><strong>Status complaint (10 queries):</strong> Citizen grievances involving pending boat engine subsidies, delayed flood compensation, reduced subsidy disbursements, biometric voucher failures, and rejected diesel claims.</li>
  <li><strong>Office lookup (10 queries):</strong> Operational queries seeking the exact issuing office, verification counter, veterinary dispensary, or grievance contact officer.</li>
</ul>

<p class="caption">Table 1: Representative parallel queries across all three administrative intents in <code>dataset.csv</code>.</p>
<table>
  <thead>
    <tr>
      <th>ID &amp; Intent</th>
      <th>English (en)</th>
      <th>Indic Translations (hi / bn / ta)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>P1</strong><br>Scheme enquiry</td>
      <td>How do I apply for crop insurance?</td>
      <td><strong>HI:</strong> फसल बीमा के लिए आवेदन कैसे करें?<br><strong>BN:</strong> ফসল বীমার জন্য কীভাবে আবেদন করব?<br><strong>TA:</strong> பயிர் காப்பீட்டுக்கு எப்படி விண்ணப்பிக்கலாம்?</td>
    </tr>
    <tr>
      <td><strong>P16</strong><br>Status complaint</td>
      <td>The subsidy amount credited to my account is less than approved.</td>
      <td><strong>HI:</strong> मेरे खाते में जमा सब्सिडी राशि स्वीकृत राशि से कम है।<br><strong>BN:</strong> আমার অ্যাকাউন্টে জমা হওয়া ভর্তুকির পরিমাণ অনুমোদিত পরিমাণের চেয়ে কম।<br><strong>TA:</strong> எனது கணக்கில் வரவு வைக்கப்பட்ட மானியத் தொகை அனுமதிக்கப்பட்டதை விட குறைவாக உள்ளது.</td>
    </tr>
    <tr>
      <td><strong>P26</strong><br>Office lookup</td>
      <td>Which counter verifies land ownership papers for crop loans?</td>
      <td><strong>HI:</strong> फसल ऋण के लिए भूमि स्वामित्व दस्तावेजों का सत्यापन किस काउंटर पर होता है?<br><strong>BN:</strong> ফসল ঋণের জন্য জমির মালিকানার নথি কোন কাউন্টারে যাচাই করা হয়?<br><strong>TA:</strong> பயிர் கடனுக்கான நில உரிமை ஆவணங்களை எந்த கவுண்டரில் சரிபார்க்கிறார்கள்?</td>
    </tr>
  </tbody>
</table>

<h3>1.3 Linguistic &amp; Script Diversity</h3>
<p>
The four evaluated languages span distinct writing systems, language families, and morphological structures:
</p>
<ul>
  <li><strong>English (<code>en</code>):</strong> Germanic language using the 26-letter Latin alphabet with analytic word boundaries separated by spaces and 1-byte ASCII encoding. Serves as the reference baseline.</li>
  <li><strong>Hindi (<code>hi</code>):</strong> Indo-Aryan language written in the <em>Devanagari</em> abugida script, featuring consonant-vowel diacritics (<em>matras</em>), conjunct ligatures, and 3-byte UTF-8 encoding per code point.</li>
  <li><strong>Bengali (<code>bn</code>):</strong> Eastern Indo-Aryan language written in the <em>Bengali-Assamese</em> abugida script, characterized by complex stacked consonant conjuncts and 3-byte UTF-8 characters.</li>
  <li><strong>Tamil (<code>ta</code>):</strong> Southern Dravidian language written in the <em>Tamil</em> script. Unlike Indo-Aryan languages, Tamil is heavily <strong>agglutinative</strong>—grammatical case, tense, and prepositions attach directly to root nouns and verbs as long multi-syllabic suffixes, increasing word length and vocabulary sparsity.</li>
</ul>

<h3>1.4 Quantitative Evaluation Metrics</h3>
<p>
For every sentence <i>s</i><sub><i>i,l</i></sub> (query index <i>i</i> ∈ {1..30}, language <i>l</i> ∈ {en, hi, bn, ta}) and tokenizer <i>T</i>, we measure:
</p>
<ul>
  <li><strong>Token Count (<i>N</i><sub>tok</sub>):</strong> Total subword or byte tokens produced when encoding <i>s</i><sub><i>i,l</i></sub> without adding special tokens (<code>[CLS]</code>, <code>[SEP]</code>, <code>&lt;s&gt;</code>) so compression comparisons remain fair across tokenizers.</li>
  <li><strong>Characters-per-Token (<i>C/T</i>):</strong> <code>len(text) / N_tok</code>. Measures linguistic granularity. Values above 3.0 indicate word/stem-level tokens; values below 1.0 prove that individual characters are being split across multiple tokens.</li>
  <li><strong>Bytes-per-Token (<i>B/T</i>):</strong> <code>len(text.encode("utf-8")) / N_tok</code>. Measures raw information compression efficiency over UTF-8 byte streams.</li>
  <li><strong>Token Premium (TP):</strong> <i>N</i>(<i>s</i><sub><i>i,l</i></sub>, <i>T</i>) / <i>N</i>(<i>s</i><sub><i>i</i>,en</sub>, <i>T</i>). Normalizes each language's token count against its exact English counterpart on the same tokenizer (English = 1.00x).</li>
  <li><strong>Cosine Similarity &amp; Separation Margin (Δ):</strong> With $L_2$-normalized embeddings (||<b>u</b>||<sub>2</sub> = 1), cosine similarity simplifies to the matrix dot product <b>u</b> · <b>v</b>. We compare average parallel similarity <i>S̄</i><sub>parallel</sub> (across the 30 true translation pairs) against average unrelated within-language similarity <i>S̄</i><sub>unrelated</sub> (across all 435 upper-triangular pairs per language), defining Margin Δ = <i>S̄</i><sub>parallel</sub> - <i>S̄</i><sub>unrelated</sub>.</li>
  <li><strong>Rank-1 &amp; Rank-3 Retrieval Accuracy:</strong> For each Indian query, all 30 English sentences are ranked by descending cosine similarity. Rank-1 checks whether the exact parallel English sentence ranks first; Rank-3 checks whether it appears within the top three retrieved candidates.</li>
</ul>

<hr>

<h2>2. Tokenizer Architecture &amp; Inefficiency Benchmarking</h2>
<h3>2.1 Mechanics of the Three Evaluated Tokenizers</h3>
<p>
Modern LLMs do not operate on raw characters or full dictionary words; instead, they rely on subword segmentation algorithms that balance vocabulary memory against sequence length. Critically, a tokenizer's efficiency for a given script is locked in during its offline vocabulary construction phase:
</p>
<ul>
  <li><strong>Byte-Pair Encoding — BPE (<code>cl100k_base</code> via <code>tiktoken</code>):</strong> Used by OpenAI GPT-3.5-Turbo and GPT-4 with a ~100k token vocabulary. Byte-level BPE starts from a base vocabulary of all 256 raw single-byte values and greedily merges the most frequently co-occurring adjacent byte pairs across its training corpus. Because the training distribution is heavily skewed toward English code and prose, multi-byte Indic character pairs rarely surpass the merge threshold, leaving Indic words unmerged.</li>
  <li><strong>SentencePiece Unigram LM (<code>xlm-roberta-base</code>):</strong> Uses a 250,000-token vocabulary trained across 100 languages with temperature-sampled multilingual balancing so low-resource languages are upsampled. Rather than bottom-up greedy merging, Unigram LM initializes a large candidate symbol set and probabilistically prunes subwords that minimally raise corpus perplexity, retaining whole Indic syllables and common morphemes prefixed with the whitespace marker <code>▁</code>.</li>
  <li><strong>WordPiece (<code>bert-base-multilingual-cased</code> / mBERT):</strong> Employs a ~119.5k cased multilingual vocabulary. WordPiece selects subword merges that maximize the likelihood of the training corpus given a unigram language model (marking non-initial continuations with <code>##</code>). Because its vocabulary is roughly half the size of XLM-R's and shares capacity across 104 languages, Indic coverage is moderate—better than BPE, yet significantly coarser than SentencePiece.</li>
</ul>

<h3>2.2 Measured Empirical Tokenization Metrics</h3>
<p>
Table 2 summarizes the mean tokenization metrics across all 30 parallel sentences (Cell 3 of <code>llm_project.ipynb</code> and <code>results/token_metrics.csv</code>).
</p>
<p class="caption">Table 2: Empirical tokenization metrics measured across 30 parallel queries per language.</p>
<table>
  <thead>
    <tr>
      <th>Tokenizer</th>
      <th>Language</th>
      <th>Avg Tokens</th>
      <th>Avg Chars/Tok</th>
      <th>Avg Bytes/Tok</th>
      <th>Avg Token Premium</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>BPE (cl100k)</strong></td>
      <td>English</td>
      <td>10.77</td>
      <td>5.19</td>
      <td>5.19</td>
      <td><strong>1.00x</strong> (Baseline)</td>
    </tr>
    <tr>
      <td>BPE (cl100k)</td>
      <td>Hindi</td>
      <td>53.53</td>
      <td>1.01</td>
      <td>2.64</td>
      <td><span class="highlight-red">5.03x</span></td>
    </tr>
    <tr>
      <td>BPE (cl100k)</td>
      <td>Bengali</td>
      <td>63.77</td>
      <td>0.81</td>
      <td>2.18</td>
      <td><span class="highlight-red">5.94x</span></td>
    </tr>
    <tr>
      <td>BPE (cl100k)</td>
      <td>Tamil</td>
      <td>78.80</td>
      <td>0.73</td>
      <td>2.01</td>
      <td><span class="highlight-red">7.40x</span></td>
    </tr>
    <tr>
      <td><strong>SentencePiece (XLM-R)</strong></td>
      <td>English</td>
      <td>13.00</td>
      <td>4.31</td>
      <td>4.31</td>
      <td><strong>1.00x</strong> (Baseline)</td>
    </tr>
    <tr>
      <td>SentencePiece (XLM-R)</td>
      <td>Hindi</td>
      <td>15.23</td>
      <td>3.59</td>
      <td>9.41</td>
      <td><span class="highlight-green">1.18x</span></td>
    </tr>
    <tr>
      <td>SentencePiece (XLM-R)</td>
      <td>Bengali</td>
      <td>16.70</td>
      <td>3.16</td>
      <td>8.49</td>
      <td><span class="highlight-green">1.28x</span></td>
    </tr>
    <tr>
      <td>SentencePiece (XLM-R)</td>
      <td>Tamil</td>
      <td>15.80</td>
      <td>3.67</td>
      <td>10.11</td>
      <td><span class="highlight-green">1.23x</span></td>
    </tr>
    <tr>
      <td><strong>WordPiece (mBERT)</strong></td>
      <td>English</td>
      <td>12.27</td>
      <td>4.59</td>
      <td>4.59</td>
      <td><strong>1.00x</strong> (Baseline)</td>
    </tr>
    <tr>
      <td>WordPiece (mBERT)</td>
      <td>Hindi</td>
      <td>24.10</td>
      <td>2.25</td>
      <td>5.88</td>
      <td>1.99x</td>
    </tr>
    <tr>
      <td>WordPiece (mBERT)</td>
      <td>Bengali</td>
      <td>25.60</td>
      <td>2.03</td>
      <td>5.45</td>
      <td>2.11x</td>
    </tr>
    <tr>
      <td>WordPiece (mBERT)</td>
      <td>Tamil</td>
      <td>25.60</td>
      <td>2.26</td>
      <td>6.23</td>
      <td>2.12x</td>
    </tr>
  </tbody>
</table>

<h3>2.3 Analytical Observations on Compression Disparities</h3>
<ul>
  <li><strong>Sub-Character Compression Inversion in BPE:</strong> For English, BPE achieves 5.19 characters per token—nearly an entire word per token. For Hindi, efficiency drops by 5x to 1.01 characters per token. For Bengali (<strong>0.81</strong>) and Tamil (<strong>0.73</strong>), <i>C/T</i> falls strictly below 1.0, proving that BPE spends more than one token on average just to represent a single Unicode character.</li>
  <li><strong>Syllable-Level Compression in SentencePiece:</strong> Under XLM-R, bytes per token rises to <strong>9.41</strong> for Hindi, <strong>8.49</strong> for Bengali, and <strong>10.11</strong> for Tamil. Because each Indic character requires 3 UTF-8 bytes, 10.11 bytes/token indicates that XLM-R routinely packs 3 to 4 Indic characters (complete syllables and case suffixes) into a single token ID.</li>
  <li><strong>Why Tamil Suffers Most under BPE:</strong> Although Hindi, Bengali, and Tamil all use 3-byte UTF-8 encodings, Tamil suffers a 7.40x average premium versus Hindi's 5.03x. Two factors drive this gap: (1) lower representation of Tamil in English-dominated web crawls used to train <code>cl100k_base</code>, and (2) Tamil's agglutinative morphology, which attaches multiple suffixes directly onto nouns and verbs, producing longer continuous character strings with almost no pre-merged byte entries.</li>
</ul>

<h3>2.4 Visual Token Premium Comparison</h3>
<div class="img-container">
  <img src="results/chart1_token_premium.png" style="max-height: 195px;">
  <div class="caption">Figure 1: Mean Token Premium (Language Tokens / English Tokens) across the 30-query parallel benchmark.</div>
</div>
<p>
Figure 1 clearly illustrates the architectural divide across the three tokenizers. The dashed horizontal line marks the <code>1.00x</code> English baseline. SentencePiece hugs the baseline across every language (<code>1.18x</code> to <code>1.28x</code>), WordPiece sits in a stable middle band (~<code>2.0x</code>), whereas BPE exhibits a steep staircase penalty climbing from <code>5.03x</code> (Hindi) to <code>5.94x</code> (Bengali) and <code>7.40x</code> (Tamil).
</p>

<hr>

<h2>3. Financial Modeling &amp; Economic Viability: "The Indic Token Tax"</h2>
<h3>3.1 Cost Modeling Formulation &amp; Parameters</h3>
<p>
Commercial LLM APIs price usage strictly per million tokens processed rather than per user query or semantic message. Consequently, tokenizer inefficiency converts directly into a hidden financial surcharge for non-English users. Using <code>cost_model.py</code> (matching Cell 5 of <code>llm_project.ipynb</code>), we simulate a mid-sized regional citizen-service portal handling <i>Q</i> = 50,000 queries per month at a representative commercial rate of <i>P</i><sub>1M</sub> = $2.50 per 1,000,000 tokens and an exchange rate of ₹84.00 per USD:
</p>
<p style="text-align: center; font-family: monospace; font-size: 8.1pt;">
Monthly Tokens = round(<i>N̄</i><sub>tok</sub> × 50,000)<br>
C<sub>monthly</sub> (USD) = (Monthly Tokens / 1,000,000) × $2.50<br>
Extra Cost vs English (INR) = (C<sub>lang</sub> − C<sub>en</sub>) × 84.0
</p>
<p>
<strong>Worked Example (BPE Tamil vs. English):</strong> On BPE <code>cl100k_base</code>, 50,000 English queries averaging 10.77 tokens consume 538,333 tokens/month ($1.35). The exact same 50,000 queries in Tamil average 78.80 tokens, consuming 3,940,000 tokens/month ($9.85)—an additional $8.50 (₹714.35) purely for expressing the identical questions in Tamil.
</p>

<h3>3.2 Measured Monthly Cost Comparison Table</h3>
<p class="caption">Table 3: Monthly API cost projection for 50,000 queries/month at $2.50/1M tokens (<code>results/cost_metrics.csv</code>).</p>
<table>
  <thead>
    <tr>
      <th>Tokenizer</th>
      <th>Language</th>
      <th>Avg Tok</th>
      <th>Monthly Tokens</th>
      <th>Cost (USD)</th>
      <th>Extra vs EN ($)</th>
      <th>Extra vs EN (₹)</th>
      <th>Surcharge %</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>BPE (cl100k)</strong></td>
      <td>English</td>
      <td>10.77</td>
      <td>538,333</td>
      <td><strong>$1.35</strong></td>
      <td>$0.00</td>
      <td>₹0.00</td>
      <td><strong>Baseline</strong></td>
    </tr>
    <tr>
      <td>BPE (cl100k)</td>
      <td>Hindi</td>
      <td>53.53</td>
      <td>2,676,667</td>
      <td>$6.69</td>
      <td>+$5.35</td>
      <td>+₹449.05</td>
      <td><span class="highlight-red">+396%</span></td>
    </tr>
    <tr>
      <td>BPE (cl100k)</td>
      <td>Bengali</td>
      <td>63.77</td>
      <td>3,188,333</td>
      <td>$7.97</td>
      <td>+$6.62</td>
      <td>+₹556.50</td>
      <td><span class="highlight-red">+490%</span></td>
    </tr>
    <tr>
      <td>BPE (cl100k)</td>
      <td>Tamil</td>
      <td>78.80</td>
      <td>3,940,000</td>
      <td><strong>$9.85</strong></td>
      <td><strong>+$8.50</strong></td>
      <td><strong>+₹714.35</strong></td>
      <td><span class="highlight-red">+630%</span></td>
    </tr>
    <tr>
      <td><strong>SentencePiece</strong></td>
      <td>English</td>
      <td>13.00</td>
      <td>650,000</td>
      <td>$1.62</td>
      <td>$0.00</td>
      <td>₹0.00</td>
      <td><strong>Baseline</strong></td>
    </tr>
    <tr>
      <td>SentencePiece</td>
      <td>Hindi</td>
      <td>15.23</td>
      <td>761,667</td>
      <td>$1.90</td>
      <td>+$0.28</td>
      <td>+₹23.45</td>
      <td><span class="highlight-green">+17%</span></td>
    </tr>
    <tr>
      <td>SentencePiece</td>
      <td>Bengali</td>
      <td>16.70</td>
      <td>835,000</td>
      <td>$2.09</td>
      <td>+$0.46</td>
      <td>+₹38.85</td>
      <td><span class="highlight-green">+28%</span></td>
    </tr>
    <tr>
      <td>SentencePiece</td>
      <td>Tamil</td>
      <td>15.80</td>
      <td>790,000</td>
      <td>$1.98</td>
      <td>+$0.35</td>
      <td>+₹29.40</td>
      <td><span class="highlight-green">+22%</span></td>
    </tr>
    <tr>
      <td><strong>WordPiece</strong></td>
      <td>English</td>
      <td>12.27</td>
      <td>613,333</td>
      <td>$1.53</td>
      <td>$0.00</td>
      <td>₹0.00</td>
      <td><strong>Baseline</strong></td>
    </tr>
    <tr>
      <td>WordPiece</td>
      <td>Hindi</td>
      <td>24.10</td>
      <td>1,205,000</td>
      <td>$3.01</td>
      <td>+$1.48</td>
      <td>+₹124.25</td>
      <td>+97%</td>
    </tr>
    <tr>
      <td>WordPiece</td>
      <td>Bengali</td>
      <td>25.60</td>
      <td>1,280,000</td>
      <td>$3.20</td>
      <td>+$1.67</td>
      <td>+₹140.00</td>
      <td>+109%</td>
    </tr>
    <tr>
      <td>WordPiece</td>
      <td>Tamil</td>
      <td>25.60</td>
      <td>1,280,000</td>
      <td>$3.20</td>
      <td>+$1.67</td>
      <td>+₹140.00</td>
      <td>+109%</td>
    </tr>
  </tbody>
</table>

<h3>3.3 Economic &amp; Operational Implications at Scale</h3>
<div class="callout">
  <div class="callout-title">The Economic Barrier to Vernacular Digital Public Infrastructure</div>
  Under BPE (<code>cl100k_base</code>), serving 50,000 queries in Tamil costs <strong>7.30x</strong> as much as English ($9.85 vs. $1.35), imposing a <strong>+630% surcharge</strong> on user prompts alone. Switching to a SentencePiece-based tokenizer cuts that Tamil overhead to just <strong>+22%</strong> ($1.98 vs. $1.62).
</div>
<ol>
  <li><strong>State-Scale Public Sector Exposure:</strong> Scaling linearly from 50,000 to 10,000,000 monthly citizen queries (200x volume), English input costs $269.25/month (~₹22,617), whereas Tamil input on BPE climbs to $1,970.00/month (~₹1,65,480)—an annual excess expenditure exceeding <strong>₹17.1 Lakhs ($20,400 USD)</strong> on short single-sentence user prompts alone.</li>
  <li><strong>Compound Output-Token Amplification:</strong> Our simulation evaluates <em>input</em> query tokens only. In production chatbots, output completion tokens are typically priced 3x–4x higher than input tokens and are generated sequentially one token at a time. When an LLM both ingests a RAG prompt and generates a multi-sentence reply in Tamil or Bengali under BPE, both billing and Time-To-Last-Token latency multiply sharply.</li>
  <li><strong>Rate-Limit &amp; Quota Discrimination:</strong> Commercial APIs enforce Tokens-Per-Minute (TPM) rate limits. Because Indic queries consume 5x–7.4x more tokens per message, regional users hit TPM throttling roughly 5 to 7 times sooner than English users at the same concurrency.</li>
</ol>

<hr>

<h2>4. Cross-Lingual Embedding Alignment &amp; Semantic Retrieval</h2>
<h3>4.1 Experimental Retrieval Protocol</h3>
<p>
In multilingual citizen-service search and RAG systems, users frequently submit queries in regional Indian languages while the canonical FAQ or policy database is maintained in English. To evaluate whether dense embedding models accurately bridge languages without explicit translation, we tested two 384-dimensional, 12-layer sentence encoders in Cell 6 of <code>llm_project.ipynb</code>:
</p>
<ul>
  <li><strong><code>sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2</code>:</strong> Trained via multilingual knowledge distillation from an English teacher model onto an XLM-RoBERTa student backbone using parallel translation pairs and mean pooling.</li>
  <li><strong><code>intfloat/multilingual-e5-small</code>:</strong> Contrastively pre-trained on 1B+ multilingual text pairs with weak supervision followed by multi-task fine-tuning. In accordance with E5's bitext retrieval specification, every input string across all four languages was prefixed with <code>"query: "</code> prior to $L_2$-normalized encoding (<code>normalize_embeddings=True</code>).</li>
</ul>
<p>
For each model, we computed two sets of cosine similarities via matrix multiplication:
</p>
<ol>
  <li><strong>Within-Language Unrelated Pairs (435 pairs/language):</strong> Extracting the upper triangle (<code>np.triu_indices(30, k=1)</code>) of <code>embs[code] @ embs[code].T</code> to measure how similar <em>different</em> queries in the same language appear to the model.</li>
  <li><strong>Cross-Lingual Parallel Pairs &amp; Ranking (30 queries/language):</strong> Computing the 30 × 30 similarity matrix <code>embs[code] @ embs["en"].T</code>. The diagonal gives the 30 true translation scores, while sorting each row measures Rank-1 and Rank-3 retrieval accuracy across all 30 English targets.</li>
</ol>

<h3>4.2 Empirical Retrieval Performance Benchmark</h3>
<p class="caption">Table 4: Cross-lingual retrieval metrics across 30 parallel queries (Notebook Cell 6 / <code>results/embedding_eval_metrics.csv</code>).</p>
<table>
  <thead>
    <tr>
      <th>Model</th>
      <th>Language</th>
      <th>Avg Parallel Sim (vs EN)</th>
      <th>Avg Unrelated Sim (Within Lang)</th>
      <th>Margin (Parallel - Unrelated)</th>
      <th>Rank-1 Acc (%)</th>
      <th>Rank-3 Acc (%)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>MiniLM-Multilingual</strong></td>
      <td>Hindi</td>
      <td>0.842</td>
      <td>0.246</td>
      <td><span class="highlight-green">+0.597</span></td>
      <td><strong>100.0%</strong></td>
      <td><strong>100.0%</strong></td>
    </tr>
    <tr>
      <td>MiniLM-Multilingual</td>
      <td>Bengali</td>
      <td>0.339</td>
      <td>0.594</td>
      <td><span class="highlight-red">-0.256</span></td>
      <td><span class="highlight-red">56.7%</span></td>
      <td><span class="highlight-red">76.7%</span></td>
    </tr>
    <tr>
      <td>MiniLM-Multilingual</td>
      <td>Tamil</td>
      <td>0.292</td>
      <td>0.781</td>
      <td><span class="highlight-red">-0.489</span></td>
      <td><span class="highlight-red">36.7%</span></td>
      <td><span class="highlight-red">60.0%</span></td>
    </tr>
    <tr>
      <td><strong>Multilingual-E5-Small</strong></td>
      <td>Hindi</td>
      <td>0.888</td>
      <td>0.780</td>
      <td><span class="highlight-green">+0.109</span></td>
      <td><strong>100.0%</strong></td>
      <td><strong>100.0%</strong></td>
    </tr>
    <tr>
      <td>Multilingual-E5-Small</td>
      <td>Bengali</td>
      <td>0.875</td>
      <td>0.790</td>
      <td><span class="highlight-green">+0.085</span></td>
      <td><strong>100.0%</strong></td>
      <td><strong>100.0%</strong></td>
    </tr>
    <tr>
      <td>Multilingual-E5-Small</td>
      <td>Tamil</td>
      <td>0.874</td>
      <td>0.810</td>
      <td><span class="highlight-green">+0.065</span></td>
      <td><strong>93.3%</strong></td>
      <td><strong>96.7%</strong></td>
    </tr>
  </tbody>
</table>

<h3>4.3 Interpreting Positive vs. Negative Separation Margins</h3>
<p>
Table 4 reveals an instructive contrast between the two models that goes deeper than raw cosine scores alone:
</p>
<ul>
  <li><strong>MiniLM's Script-Dependent Collapse:</strong> On Hindi, MiniLM behaves cleanly (parallel similarity 0.842 vs. unrelated 0.246, yielding a wide +0.597 margin and 100.0% Rank-1 accuracy). However, on Bengali, parallel similarity plunges to 0.339 while unrelated Bengali sentences score 0.594 (margin <strong>-0.256</strong>). On Tamil, this inversion worsens drastically: true Tamil–English translations score just <strong>0.292</strong> while completely unrelated Tamil sentences score <strong>0.781</strong> (margin <strong>-0.489</strong>), dragging Rank-1 retrieval down to <strong>36.7%</strong>.</li>
  <li><strong>Why E5-Small Succeeds Despite Higher Baseline Similarity:</strong> Notice that E5-Small exhibits higher average unrelated within-language similarity (0.780–0.810) than MiniLM does on Hindi (0.246)—a well-known geometric property of contrastively trained E5 embeddings inhabiting a narrow cone. Yet E5-Small still achieves <strong>100.0%</strong> Rank-1 accuracy on Hindi and Bengali and <strong>93.3%</strong> on Tamil (<strong>96.7%</strong> Rank-3). Why? Because its cross-lingual parallel similarity remains consistently higher (0.874–0.888) with tight variance, preserving a clean positive separation margin (+0.065 to +0.109) across every script!</li>
</ul>

<h3>4.4 Similarity Distribution Visualization</h3>
<div class="img-container">
  <img src="results/chart2_similarity_distribution.png" style="max-height: 185px;">
  <div class="caption">Figure 2: Density distributions of Parallel (true translation) vs. Unrelated (same-language) cosine similarities (Notebook Cell 7).</div>
</div>
<p>
Figure 2 visually confirms the numerical story in Table 4. In the left panel (<code>MiniLM-Multilingual</code>), the dark parallel distribution smears thinly across the entire axis from ~0.1 to 0.9, overlapping heavily behind the unrelated curve and pulling the parallel mean (vertical dark dashed line) well below the unrelated mean for Bengali and Tamil. In the right panel (<code>Multilingual-E5-Small</code>), the parallel distribution forms a sharp, narrow peak centered near ~0.88 cleanly to the right of the unrelated distribution.
</p>

<h3>4.5 Theoretical Root Cause: Anisotropy &amp; the "Hubness" Effect</h3>
<div class="callout">
  <div class="callout-title">Language Identity Domination in Vector Space</div>
  In MiniLM's embedding manifold, sentences written in lower-resource scripts (Bengali and Tamil) lack dense cross-lingual anchor supervision during distillation. Consequently, their embeddings collapse into a tight script-specific cluster governed by shared surface tokens rather than semantic intent. Two unrelated Tamil sentences (e.g., a crop insurance question and a land ownership counter lookup) yield <strong>0.781</strong> cosine similarity merely because both are Tamil, while the true English translation sits far away at <strong>0.292</strong>.
</div>

<hr>

<h2>5. Root-Cause Investigation: UTF-8 Byte Fragmentation in BPE</h2>
<h3>5.1 UTF-8 Encoding Structure &amp; Byte-Fallback Mechanics</h3>
<p>
To diagnose why <code>cl100k_base</code> inflates Indic token counts by up to 9.40x, Cell 8 of <code>llm_project.ipynb</code> inspects the exact raw byte sequences emitted by <code>bpe_tok.decode_single_token_bytes(tid)</code>. Under the variable-length <strong>UTF-8</strong> encoding standard:
</p>
<ul>
  <li><strong>ASCII / English:</strong> Every character occupies exactly <strong>1 byte</strong> (<code>0x00</code>–<code>0x7F</code>), mapping 1-to-1 to base single-byte tokens and readily merging into whole words.</li>
  <li><strong>Indic Unicode Blocks:</strong> Devanagari (<code>U+0900</code>–<code>U+097F</code>), Bengali (<code>U+0980</code>–<code>U+09FF</code>), and Tamil (<code>U+0B80</code>–<code>U+0BFF</code>) occupy code points between <code>U+0800</code> and <code>U+FFFF</code>, so <em>every single letter and vowel sign</em> requires <strong>3 bytes</strong> in UTF-8 (always beginning with lead byte <code>0xE0</code>, e.g., <code>0xE0 0xAE ...</code> for Tamil).</li>
</ul>
<p>
When a BPE vocabulary lacks merged 3-byte Indic characters, it splits a single character across multiple tokens (for instance, emitting a 2-byte prefix <code>b'\xe0\xae'</code> as one token and the trailing byte <code>b'\xaa'</code> as a second token). Calling <code>.decode("utf-8")</code> on either fragment in isolation raises a <code>UnicodeDecodeError</code>—confirming that the token does not even represent a complete readable character.
</p>

<h3>5.2 Empirical Breakdown: Top-5 Worst Fragmented Sentences</h3>
<p class="caption">Table 5: Top-5 highest token-premium sentences in BPE <code>cl100k_base</code> (Notebook Cell 8 / <code>results/byte_fragmentation_summary.csv</code>).</p>
<table>
  <thead>
    <tr>
      <th>Rank &amp; ID</th>
      <th>Language</th>
      <th>EN BPE</th>
      <th>TA BPE</th>
      <th>XLM-R</th>
      <th>Premium</th>
      <th>Broken UTF-8 Fragments</th>
      <th>Fragment %</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>#1 | P26</strong></td>
      <td>Tamil</td>
      <td>10</td>
      <td>94</td>
      <td>21</td>
      <td><span class="highlight-red">9.40x</span></td>
      <td>88 / 94</td>
      <td><strong>93.6%</strong></td>
    </tr>
    <tr>
      <td><strong>#2 | P16</strong></td>
      <td>Tamil</td>
      <td>12</td>
      <td>112</td>
      <td>19</td>
      <td><span class="highlight-red">9.33x</span></td>
      <td>104 / 112</td>
      <td><strong>92.9%</strong></td>
    </tr>
    <tr>
      <td><strong>#3 | P30</strong></td>
      <td>Tamil</td>
      <td>9</td>
      <td>84</td>
      <td>13</td>
      <td><span class="highlight-red">9.33x</span></td>
      <td>78 / 84</td>
      <td><strong>92.9%</strong></td>
    </tr>
    <tr>
      <td><strong>#4 | P11</strong></td>
      <td>Tamil</td>
      <td>10</td>
      <td>90</td>
      <td>20</td>
      <td><span class="highlight-red">9.00x</span></td>
      <td>78 / 90</td>
      <td><strong>86.7%</strong></td>
    </tr>
    <tr>
      <td><strong>#5 | P17</strong></td>
      <td>Tamil</td>
      <td>12</td>
      <td>106</td>
      <td>20</td>
      <td><span class="highlight-red">8.83x</span></td>
      <td>100 / 106</td>
      <td><strong>94.3%</strong></td>
    </tr>
  </tbody>
</table>

<h3>5.3 Raw Byte Buffer Trace: Case Study P26</h3>
<p>
Comparing query <strong>P26</strong> side by side exposes the mechanics of byte-fallback fragmentation:
</p>
<ul>
  <li><strong>English (10 BPE tokens):</strong> <em>"Which counter verifies land ownership papers for crop loans?"</em></li>
  <li><strong>Tamil (94 BPE tokens vs. 21 XLM-R tokens):</strong> <em>"பயிர் கடனுக்கான நில உரிமை ஆவணங்களை எந்த கவுண்டரில் சரிபார்க்கிறார்கள்?"</em></li>
</ul>
<pre>
# Raw Byte Buffer emitted by BPE (cl100k_base) for P26 (first 12 of 94 tokens):
[b'\xe0\xae', b'\xaa', b'\xe0\xae', b'\xaf', b'\xe0\xae\xbf\xe0\xae', b'\xb0',
 b'\xe0\xaf\x8d', b' \xe0\xae', b'\x95', b'\xe0\xae', b'\x9f', b'\xe0\xae']
-&gt; Broken UTF-8 byte fragments: 88 / 94 (93.6% fail standalone UTF-8 decoding!)

# Native Syllabic Tokens emitted by SentencePiece (xlm-roberta-base) for P26 (first 12 of 21 tokens):
['▁ப', 'யி', 'ர்', '▁கட', 'னு', 'க்கான', '▁நில', '▁உரிமை', '▁ஆவண', 'ங்களை', '▁எந்த', '▁க']
-&gt; Intact syllabic &amp; morphemic subwords; 0% byte fallback.
</pre>
<p>
In query <strong>P17</strong> (<em>"My diesel subsidy claim for last month was rejected without reason."</em>), the fragmentation rate reaches <strong>94.3%</strong> (100 out of 106 BPE tokens are invalid standalone UTF-8 byte fragments), whereas XLM-R encodes the entire sentence in just 20 clean tokens.
</p>

<h3>5.4 Downstream Architectural Consequences in Transformers</h3>
<ol>
  <li><strong>Quadratic Self-Attention Compute Blowup:</strong> Standard Transformer self-attention scales quadratically with sequence length <i>L</i>: <i>O</i>(<i>L</i><sup>2</sup> · <i>d</i>). A 7.4x sequence expansion in Tamil scales attention matrix operations by (7.4)<sup>2</sup> ≈ <strong>54.8x</strong>, forcing the model to compute pairwise attention scores across raw byte fragments instead of semantic words.</li>
  <li><strong>Effective Context Window Starvation:</strong> Because an 8,192-token context limit is measured in tokens rather than words, it accommodates roughly 6,200 English words (~10.77 tokens per ~8.5-word sentence) but collapses to fewer than ~850 Tamil words under BPE—crippling multi-document RAG synthesis.</li>
  <li><strong>Key-Value (KV) Cache &amp; Reasoning Budget Drain:</strong> During autoregressive generation, each token appends a Key and Value vector to GPU memory, increasing KV-cache footprint by up to 7.4x. Moreover, a fixed 200-token output cap yields ~150 English words of explanation, but only ~25 Tamil words when spent 1–2 bytes at a time.</li>
</ol>

<hr>

<h2>6. Modular Software Architecture &amp; Reproducibility</h2>
<p>
To transition these notebook experiments into a reproducible software package, the codebase is organized into modular Python scripts alongside an interactive dashboard (hosted in the project repository and Colab):
</p>
<ul>
  <li><code>data_generator.py</code>: Materializes the 30-query parallel corpus into <code>data/dataset.csv</code> across all 3 intents and 4 languages.</li>
  <li><code>tokenizer_benchmark.py</code>: Benchmarks <code>cl100k_base</code>, <code>xlm-roberta-base</code>, and <code>bert-base-multilingual-cased</code>, exporting <code>results/token_metrics.csv</code> and Figure 1 (<code>results/chart1_token_premium.png</code>).</li>
  <li><code>cost_model.py</code>: Evaluates monthly token volume, USD/INR costs, and percentage surcharges, exporting <code>results/cost_metrics.csv</code>.</li>
  <li><code>embedding_eval.py</code>: Computes cross-lingual separation margins and Rank-1/Rank-3 metrics, exporting <code>results/embedding_eval_metrics.csv</code> and Figure 2 (<code>results/chart2_similarity_distribution.png</code>).</li>
  <li><code>byte_fragmentation.py</code>: Inspects UTF-8 byte-fallback ratios on the top-5 worst sentences, exporting <code>results/byte_fragmentation_summary.csv</code>.</li>
  <li><code>evaluate.py</code>: Master 5-stage evaluation runner executing the entire benchmark suite sequentially.</li>
  <li><code>app.py</code>: Interactive Streamlit web dashboard featuring a live Indic Token Tax calculator, side-by-side MiniLM vs. E5-Small search comparison, metric tables, and byte-buffer trace inspection.</li>
  <li><code>generate_pdf_report.py</code>: Compiles this 15-page A5 technical evaluation report via PyMuPDF (<code>fitz.Story</code>).</li>
</ul>

<hr>

<h2>7. Production Recommendations &amp; Viva Defense Guide</h2>
<h3>7.1 Architectural Design Rules for Multilingual Deployments</h3>
<ul>
  <li><strong>Rule 1 (Reject English-Centric BPE for Indic Interfaces):</strong> When deploying regional-language chatbots or fine-tuning open-weight models, prioritize tokenizers built with balanced multilingual unigram or expanded Indic vocabularies (e.g., XLM-RoBERTa, Gemma-2, or Indic-adapted tokenizers) to eliminate the 5x–9.4x token tax.</li>
  <li><strong>Rule 2 (Mandate Contrastive Multilingual Encoders):</strong> Never deploy legacy distilled sentence transformers such as <code>paraphrase-multilingual-MiniLM-L12-v2</code> on Bengali or Tamil retrieval pipelines without explicit cross-lingual re-alignment. Use contrastively trained encoders like <code>multilingual-e5-small</code> (with appropriate <code>query: </code> prefixes) to guarantee positive separation margins.</li>
  <li><strong>Rule 3 (English-Pivot Gateway for Proprietary BPE APIs):</strong> If an enterprise system is strictly bound to a BPE-priced proprietary API, introduce a lightweight Indic-to-English translation layer at the gateway before vector search and LLM reasoning—eliminating up to 73% of excess token consumption while preserving retrieval precision.</li>
  <li><strong>Rule 4 (Language-Normalized Rate Quotas):</strong> Public sector AI gateways should calibrate user rate limits and token budgets by character or intent parity rather than raw BPE token counts so vernacular citizens are not throttled prematurely.</li>
</ul>

<h3>7.2 High-Yield Viva Questions &amp; Model Answers</h3>
<ol>
  <li><strong>What is the "Indic Token Tax" and what causes it mechanically?</strong><br>
  <em>Answer:</em> It is the 5x–9.4x inflation in token count imposed on Indian scripts by Latin-centric tokenizers like OpenAI's BPE (<code>cl100k_base</code>). Because Indic Unicode characters require 3 bytes in UTF-8 and lack merged vocabulary entries in BPE, the tokenizer falls back to emitting broken single- and double-byte fragments.</li>
  <li><strong>Why does SentencePiece (XLM-R) achieve near-parity across languages?</strong><br>
  <em>Answer:</em> SentencePiece uses a 250,000-token Unigram Language Model trained on temperature-balanced data across 100 languages. It retains complete Indic syllables and suffixes as single tokens (averaging 8.49–10.11 bytes/token), keeping its token premium between 1.18x and 1.28x.</li>
  <li><strong>Why does MiniLM fail on Bengali and Tamil while succeeding on Hindi?</strong><br>
  <em>Answer:</em> MiniLM's distillation corpus provides stronger cross-lingual coverage for Hindi than for Bengali and Tamil. In its vector space, Bengali and Tamil suffer from script-level anisotropy ("Hubness"): unrelated sentences in the same script cluster tightly together (0.781 cosine similarity in Tamil) while true English translations fall far away (0.292), yielding negative separation margins (-0.256 and -0.489).</li>
  <li><strong>How does Multilingual-E5-Small avoid this collapse even though its unrelated similarity is ~0.80?</strong><br>
  <em>Answer:</em> Contrastively trained E5 embeddings occupy a narrower geometric cone where all similarities sit higher (~0.78–0.89), yet E5 keeps a tight variance and a consistent positive margin (+0.065 to +0.109) between parallel pairs (0.874–0.888) and unrelated pairs. That positive gap yields 100.0% Rank-1 accuracy in Hindi and Bengali and 93.3% in Tamil.</li>
  <li><strong>Why did your notebook prepend <code>"query: "</code> to every sentence in E5-Small?</strong><br>
  <em>Answer:</em> E5 models are trained with instruction prefixes (<code>"query: "</code> and <code>"passage: "</code>). For symmetric cross-lingual bitext retrieval—matching a query-length sentence in an Indian language directly against its parallel query-length English counterpart—applying <code>"query: "</code> uniformly preserves symmetry in the normalized dot-product space.</li>
  <li><strong>Beyond API billing, how does token inflation hurt Transformer performance?</strong><br>
  <em>Answer:</em> Self-attention scales quadratically with token length (<i>O</i>(<i>L</i><sup>2</sup>)), turning a 7.4x Tamil inflation into ~54.8x more attention FLOPs. It also expands KV-cache GPU memory by 7.4x, shrinks an 8k context window from ~6,200 English words to under ~850 Tamil words, and degrades reasoning depth per token budget.</li>
</ol>

<hr>

<div class="callout" style="background-color: #f6f8fa; border-left: 3.5px solid #0d2137;">
  <strong>Project Source Code &amp; Reproduction Environment:</strong><br>
  The complete implementation, dataset, and reproducible experimental runs are hosted on Google Colab:<br>
  <a href="https://colab.research.google.com/drive/1dwSxuGSHwO1t9HedjU5-ZbxrldAT24oa?usp=sharing"><strong>https://colab.research.google.com/drive/1dwSxuGSHwO1t9HedjU5-ZbxrldAT24oa?usp=sharing</strong></a>
</div>

</body>
</html>
"""

def generate_pdf(output_filename):
    arch = fitz.Archive(".")
    story = fitz.Story(html=html_content, archive=arch)
    temp_pdf = "/tmp/temp_report.pdf"
    writer = fitz.DocumentWriter(temp_pdf)
    rect = fitz.paper_rect("a5")
    where = rect + (33, 32, -33, -32)

    page_count = 0
    more = 1
    while more:
        page_count += 1
        dev = writer.begin_page(rect)
        more, _ = story.place(where)
        story.draw(dev)
        writer.end_page()
    writer.close()

    # Open the generated PDF and add clickable links
    colab_url = "https://colab.research.google.com/drive/1dwSxuGSHwO1t9HedjU5-ZbxrldAT24oa?usp=sharing"
    doc = fitz.open(temp_pdf)
    for pno, page in enumerate(doc):
        quads = page.search_for("colab.research.google.com")
        for r in quads:
            # Expand rectangle slightly to make clicking easier
            clickable_rect = fitz.Rect(r.x0 - 2, r.y0 - 2, r.x1 + 100, r.y1 + 2)
            page.insert_link({'kind': fitz.LINK_URI, 'from': clickable_rect, 'uri': colab_url})

    doc.save(output_filename)
    doc.close()
    print(f"Generated {output_filename} with {page_count} pages and clickable links.")

if __name__ == "__main__":
    generate_pdf("Project_Report.pdf")
