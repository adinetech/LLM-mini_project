import fitz
import re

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
    font-size: 9.25pt;
    line-height: 1.34;
    color: #111111;
    margin: 0;
    padding: 0;
  }
  h1 {
    font-size: 16.5pt;
    line-height: 1.2;
    margin: 0 0 5px 0;
    font-weight: bold;
    color: #0d2137;
  }
  .meta-box {
    margin: 4px 0 7px 0;
    padding: 5px 7px;
    background-color: #f6f8fa;
    border-left: 3.5px solid #1a56db;
    font-size: 8.1pt;
    line-height: 1.38;
  }
  .meta-box strong {
    color: #0d2137;
  }
  hr {
    border: none;
    border-top: 1px solid #c0c0c0;
    margin: 6px 0 8px 0;
  }
  h2 {
    font-size: 11.8pt;
    line-height: 1.22;
    margin: 9px 0 4px 0;
    font-weight: bold;
    color: #0d2137;
    border-bottom: 1px solid #d0d7de;
    padding-bottom: 2px;
  }
  h3 {
    font-size: 9.6pt;
    line-height: 1.22;
    margin: 7px 0 3px 0;
    font-weight: bold;
    color: #1f2937;
  }
  h4 {
    font-size: 8.7pt;
    line-height: 1.22;
    margin: 5px 0 2px 0;
    font-weight: bold;
    color: #374151;
  }
  p {
    margin: 0 0 4.5px 0;
    text-align: justify;
  }
  ul, ol {
    margin: 2px 0 5px 15px;
    padding: 0;
  }
  li {
    margin-bottom: 2.5px;
    line-height: 1.3;
  }
  table {
    width: 100%;
    border-collapse: collapse;
    margin: 5px 0 7px 0;
    font-size: 7.15pt;
    line-height: 1.18;
  }
  th, td {
    border: 1px solid #d0d7de;
    padding: 3px 4.5px;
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
    line-height: 1.18;
    background-color: #f6f8fa;
    border: 1px solid #e1e4e8;
    border-radius: 3px;
    padding: 4px 6px;
    margin: 4px 0 5px 0;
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
    padding: 4.5px 6.5px;
    margin: 5px 0;
    font-size: 8.0pt;
    line-height: 1.28;
  }
  .callout-title {
    font-weight: bold;
    color: #1a56db;
    margin-bottom: 2px;
  }
  .img-container {
    text-align: center;
    margin: 5px 0;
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
<h1>Technical Evaluation Report:<br>Multilingual Tokenization Efficiency, Cross-Lingual Alignment, & the Indic Token Tax</h1>

<div class="meta-box">
  <strong>Course:</strong> LLM & Multilingual Natural Language Processing — Case Study 85<br>
  <strong>Institution:</strong> Stonebridge Engineering College — Research Repository<br>
  <strong>Topic:</strong> Comparative Analysis of Multilingual Tokenizers, Cross-Lingual Semantic Retrieval, & Indic Token Economics<br>
  <strong>Date:</strong> Academic Year 2025–2026<br>
  <strong>Interactive Colab Notebook:</strong> <a href="https://colab.research.google.com/drive/1dwSxuGSHwO1t9HedjU5-ZbxrldAT24oa?usp=sharing">https://colab.research.google.com/drive/1dwSxuGSHwO1t9HedjU5-ZbxrldAT24oa?usp=sharing</a>
</div>

<hr>

<h2>Executive Summary</h2>
<p>
This technical report documents the empirical design, quantitative benchmarking, and architectural evaluation of multilingual Large Language Model (LLM) components deployed across low-resource Indic scripts. While contemporary foundational models are advertised as universally multilingual, standard subword tokenization algorithms and dense vector embedding spaces impose severe structural penalties on non-Latin scripts. These structural biases manifest as acute token inflation (the <em>"Indic Token Tax"</em>), byte-fallback fragmentation, prohibitive API inference surcharges, and semantic manifold collapse during cross-lingual retrieval.
</p>
<p>
To rigorously investigate and isolate these issues, we designed and executed an empirical benchmark over an administrative citizen-services parallel corpus consisting of 30 parallel queries evaluated across four languages: <strong>English (en)</strong>, <strong>Hindi (hi)</strong>, <strong>Bengali (bn)</strong>, and <strong>Tamil (ta)</strong>, spanning three core administrative intents: <em>Scheme enquiry</em>, <em>Status complaint</em>, and <em>Office lookup</em>.
</p>
<p>
Our primary empirical investigations evaluate two critical layers of the multilingual LLM infrastructure:
</p>
<ol>
  <li><strong>Subword Tokenizer Representation:</strong> Comparative analysis of Byte-Pair Encoding (<code>cl100k_base</code> / OpenAI GPT-4), SentencePiece Unigram LM (<code>xlm-roberta-base</code>), and WordPiece (<code>bert-base-multilingual-cased</code> / mBERT).</li>
  <li><strong>Economic Cost Modeling:</strong> Formulation of an inference pricing simulation at $2.50 per 1M tokens across 50,000 queries/month in USD and INR.</li>
  <li><strong>Cross-Lingual Dense Vector Alignment:</strong> Retrieval evaluation of <code>paraphrase-multilingual-MiniLM-L12-v2</code> versus <code>multilingual-e5-small</code> under cosine similarity, measuring cross-lingual separation margins and Rank-1/Rank-3 retrieval accuracy.</li>
  <li><strong>Byte-Level UTF-8 Decomposition:</strong> Deep-dive byte buffer inspection exposing the mechanics of broken byte fragments and context window exhaustion.</li>
</ol>
<p>
Key findings from our empirical benchmarking include:
</p>
<ul>
  <li><strong>Extreme Token Inflation under BPE:</strong> Relative to the English baseline (10.77 tokens/sentence), BPE cl100k expands Hindi by <strong>5.03x</strong> (53.53 tokens), Bengali by <strong>5.94x</strong> (63.77 tokens), and Tamil by <strong>7.40x</strong> (78.80 tokens), with individual sentences reaching up to <strong>9.40x</strong>. SentencePiece achieves near parity (1.18x–1.28x).</li>
  <li><strong>Economic Surcharge on Regional Users:</strong> For 50,000 queries/month, Tamil inference costs $9.85/mo under BPE versus $1.35/mo for English—a <strong>630% surcharge</strong> (₹714.35 extra). Under SentencePiece, Tamil costs only $1.98/mo (an incremental $0.35/mo).</li>
  <li><strong>Catastrophic Cross-Lingual Collapse in MiniLM:</strong> While performing adequately on Hindi (Rank-1 Acc 100%, margin +0.597), <code>MiniLM-Multilingual</code> completely fails on Bengali (Rank-1 Acc <strong>56.7%</strong>, margin <strong>-0.256</strong>) and Tamil (Rank-1 Acc <strong>36.7%</strong>, margin <strong>-0.489</strong>). Negative margins prove that unrelated within-language queries score higher than true translations. Conversely, <code>multilingual-e5-small</code> maintains robust positive margins (+0.065 to +0.109) with <strong>100%</strong> Rank-1 in Hindi and Bengali, and <strong>93.3%</strong> in Tamil.</li>
  <li><strong>Byte-Level Token Fragmentation:</strong> In the worst 5 Tamil sentences under BPE, <strong>86.7% to 94.3%</strong> of generated tokens are isolated UTF-8 byte fragments, causing acute attention complexity inflation (<i>O</i>(<i>L</i><sup>2</sup>)) and context window starvation.</li>
</ul>

<hr>

<h2>1. Experimental Dataset & Evaluation Methodology</h2>
<h3>1.1 Parallel Corpus Architecture</h3>
<p>
To ensure ecological validity, the benchmark dataset was curated around real-world citizen interactions with public sector e-governance systems in India. The corpus contains 30 unique intents distributed evenly across three operational domains:
</p>
<ul>
  <li><strong>Scheme enquiry (P1–P10):</strong> Citizen questions regarding eligibility, documentation, and application procedures for welfare programs (e.g., crop insurance, solar pumping subsidies, organic farming training).</li>
  <li><strong>Status complaint (P11–P20):</strong> Citizen grievances regarding delayed subsidies, partial disbursements, rejected claims, and biometric verification failures.</li>
  <li><strong>Office lookup (P21–P30):</strong> Queries locating physical administrative centers, authorized officers, grievance cells, and document verification counters.</li>
</ul>
<p>
Each intent is formulated in parallel across four distinct languages:
</p>
<ul>
  <li><strong>English (en):</strong> Latin alphabet, reference baseline.</li>
  <li><strong>Hindi (hi):</strong> Devanagari script, Indo-Aryan branch (~600M speakers).</li>
  <li><strong>Bengali (bn):</strong> Bengali-Assamese script, Eastern Indo-Aryan branch (~300M speakers).</li>
  <li><strong>Tamil (ta):</strong> Tamil script, Southern Dravidian family (~85M speakers).</li>
</ul>

<h3>1.2 Quantitative Formulation of Metrics</h3>
<p>
For each sentence <i>s</i><sub><i>i,l</i></sub> (sentence index <i>i</i> ∈ {1..30}, language <i>l</i> ∈ {en, hi, bn, ta}) and tokenizer <i>T</i>:
</p>
<ul>
  <li><strong>Token Count:</strong> <i>N</i>(<i>s</i><sub><i>i,l</i></sub>, <i>T</i>) = |<i>T</i>(<i>s</i><sub><i>i,l</i></sub>)|.</li>
  <li><strong>Characters-per-Token:</strong> <i>C</i>/<i>T</i> = len(<i>s</i><sub><i>i,l</i></sub>) / <i>N</i>(<i>s</i><sub><i>i,l</i></sub>, <i>T</i>).</li>
  <li><strong>Bytes-per-Token:</strong> <i>B</i>/<i>T</i> = len(encode<sub>utf8</sub>(<i>s</i><sub><i>i,l</i></sub>)) / <i>N</i>(<i>s</i><sub><i>i,l</i></sub>, <i>T</i>).</li>
  <li><strong>Token Premium:</strong> TP(<i>s</i><sub><i>i,l</i></sub>, <i>T</i>) = <i>N</i>(<i>s</i><sub><i>i,l</i></sub>, <i>T</i>) / <i>N</i>(<i>s</i><sub><i>i</i>,en</sub>, <i>T</i>).</li>
  <li><strong>Cosine Similarity:</strong> <i>S</i>(<b>u</b>, <b>v</b>) = (<b>u</b> · <b>v</b>) / (||<b>u</b>||<sub>2</sub> ||<b>v</b>||<sub>2</sub>).</li>
  <li><strong>Cross-Lingual Separation Margin:</strong> Δ = <i>S̄</i><sub>parallel</sub> - <i>S̄</i><sub>unrelated</sub>.</li>
</ul>

<hr>

<h2>2. Tokenizer Architecture & Inefficiency Benchmarking</h2>
<h3>2.1 Theoretical Foundations of Tested Subword Tokenizers</h3>
<p>
Subword tokenizers balance vocabulary size against sequence length. However, their compression efficiency is dictated by the composition of their initial training corpus:
</p>
<ul>
  <li><strong>Byte-Pair Encoding (BPE, <code>cl100k_base</code>):</strong> Used by OpenAI GPT-3.5 and GPT-4 (<i>V</i> ≈ 100,000). BPE begins with individual UTF-8 bytes and iteratively merges the most frequent adjacent pairs. Because the training corpus is overwhelmingly English and Latin-script text, Indic character sequences rarely achieve sufficient merge frequency. Consequently, Indic scripts fall back to isolated single-byte or two-byte tokens.</li>
  <li><strong>SentencePiece Unigram (<code>xlm-roberta-base</code>):</strong> Implements a vocabulary of <i>V</i> = 250,000 trained over 100 languages with multinomial corpus weighting. Rather than greedy bottom-up merging, Unigram LM starts with a massive candidate vocabulary and iteratively prunes subwords that minimize the increase in corpus perplexity. Crucially, its vocabulary includes full Indic syllables and consonant-vowel ligatures.</li>
  <li><strong>WordPiece (<code>bert-base-multilingual-cased</code> / mBERT):</strong> Employs a vocabulary of <i>V</i> ≈ 119,547. Merges subwords based on maximizing the mutual information of language modeling likelihood. While superior to BPE, its smaller vocabulary size restricts full syllabic coverage for Dravidian languages.</li>
</ul>

<h3>2.2 Measured Empirical Tokenization Metrics Table</h3>
<p class="caption">Table 1: Empirical tokenization metrics measured across 30 parallel queries (Notebook Cell 3).</p>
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

<h3>2.3 Detailed Inefficiency Analysis</h3>
<p>
The empirical findings in Table 1 reveal striking architectural disparities:
</p>
<ul>
  <li><strong>Compression Inversion in BPE:</strong> In English, BPE averages 5.19 characters per token (each token encodes approximately a full word or root morpheme). In Tamil, characters-per-token plummets to <strong>0.73</strong>, and in Bengali to <strong>0.81</strong>. When <i>C/T</i> &lt; 1.0, the tokenizer is actively fragmenting single unicode characters across multiple token IDs!</li>
  <li><strong>Bytes-per-Token Compression:</strong> Under SentencePiece (XLM-R), Bytes-per-token reaches <strong>10.11</strong> for Tamil and <strong>9.41</strong> for Hindi, indicating that each XLM-R token encapsulates full multi-byte syllable blocks (3 to 4 UTF-8 characters). In BPE, bytes-per-token collapses to <strong>2.01</strong>, proving near-total fallback to raw byte buffers.</li>
</ul>

<h3>2.4 Empirical Visual Comparison</h3>
<div class="img-container">
  <img src="results/chart1_token_premium.png" style="max-height: 190px;">
  <div class="caption">Figure 1: Token Premium relative to English across the three evaluated tokenizers (Notebook Cell 4).</div>
</div>
<p>
As visualized in Figure 1, the Token Premium across languages demonstrates the stark bifurcation between Latin-centric tokenizers (BPE) and balanced multilingual tokenizers (SentencePiece):
</p>
<ul>
  <li><strong>BPE cl100k:</strong> Displays severe script penalty scaling with linguistic distance from Latin: Hindi (5.03x) → Bengali (5.94x) → Tamil (7.40x).</li>
  <li><strong>SentencePiece (XLM-R):</strong> Exhibits virtually flat compression ratios across all language families (1.18x to 1.28x), achieving true linguistic equity.</li>
  <li><strong>WordPiece (mBERT):</strong> Imposes a moderate, uniform ~2.0x overhead across all Indic languages.</li>
</ul>

<hr>

<h2>3. Financial Modeling & Economic Viability: "The Indic Token Tax"</h2>
<h3>3.1 Formal Cost Simulation Framework</h3>
<p>
In commercial LLM deployments (e.g., OpenAI API, Anthropic Claude, Google Cloud Vertex AI), billing is strictly denominated in tokens consumed rather than characters or user interactions. We formalize the monthly inference cost <i>C</i><sub>monthly</sub> for an institutional public service portal as:
</p>
<p style="text-align: center; font-family: monospace; font-size: 8.0pt;">
C<sub>monthly</sub> = ((<i>N̄</i><sub>tok</sub> × <i>Q</i>) / 1,000,000) × <i>P</i><sub>1M</sub>
</p>
<p>
Where <i>Q</i> = 50,000 monthly citizen queries, <i>P</i><sub>1M</sub> = $2.50 per 1M blended input tokens, and Exchange Rate = 84.00 INR/USD.
</p>

<h3>3.2 Measured Monthly Cost Comparison Table</h3>
<p class="caption">Table 2: Monthly inference cost simulation for 50,000 queries at $2.50/1M tokens (Notebook Cell 5).</p>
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

<h3>3.3 Systemic Implications of the Indic Token Tax</h3>
<div class="callout">
  <div class="callout-title">The Economic Barrier to Vernacular Digital Public Infrastructure</div>
  Under BPE (cl100k), processing 50,000 citizen queries in Tamil costs <strong>7.30x</strong> as much as English ($9.85 vs. $1.35), imposing a direct <strong>630% financial surcharge</strong> simply because of the user's native tongue.
</div>
<p>
The financial modeling in Table 2 establishes critical public policy and engineering takeaways:
</p>
<ol>
  <li><strong>Macro-Scale Public Sector Exposure:</strong> In an institutional deployment serving 10,000,000 citizen requests per month: English costs $269.25 (~₹22,600), while Tamil costs $1,970.00 (~₹1,65,480). The cumulative annual economic penalty exceeds <strong>₹17.1 Lakhs ($20,400 USD)</strong> on input tokens alone!</li>
  <li><strong>Latency and Memory Amplification:</strong> Token inflation directly inflates Time-To-First-Token (TTFT) and decode latency, while expanding Key-Value (KV) cache memory consumption by up to 7.4x.</li>
</ol>

<hr>

<h2>4. Cross-Lingual Embedding Alignment & Semantic Retrieval</h2>
<h3>4.1 Candidate Embedding Architectures</h3>
<p>
Retrieval-Augmented Generation (RAG) pipelines in multilingual settings rely on cross-lingual semantic matching: users query in vernacular Indic languages, while institutional reference documents are indexed in English. We benchmarked two prominent multilingual dense embedding models:
</p>
<ul>
  <li><strong><code>paraphrase-multilingual-MiniLM-L12-v2</code>:</strong> 384 dimensions, 12 layers, 117M parameters. Derived from XLM-RoBERTa, fine-tuned on parallel translation pairs using mean-pooling.</li>
  <li><strong><code>multilingual-e5-small</code>:</strong> 384 dimensions, 12 layers, 117M parameters. Pre-trained on 1B+ multilingual text pairs with weak supervision and contrastive instruction fine-tuning. Utilizes <code>query: </code> / <code>passage: </code> task prefixes.</li>
</ul>

<h3>4.2 Empirical Retrieval Performance Benchmark</h3>
<p class="caption">Table 3: Cross-lingual retrieval metrics across 30 parallel queries (Notebook Cell 6).</p>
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

<h3>4.3 Detailed Performance Analysis & Anisotropy</h3>
<p>
The benchmark metrics in Table 3 reveal a critical failure mode in <code>MiniLM-Multilingual</code>:
</p>
<ul>
  <li><strong>The Negative Separation Margin:</strong> For a retrieval model to function reliably, the semantic similarity between parallel translation pairs (<i>S</i><sub>parallel</sub>) must exceed the similarity between unrelated sentences in the same language (<i>S</i><sub>unrelated</sub>), producing a positive margin: Δ = <i>S</i><sub>parallel</sub> - <i>S</i><sub>unrelated</sub> &gt; 0.</li>
  <li><strong>MiniLM's Catastrophic Breakdown:</strong> While MiniLM excels in Hindi (Δ = +0.597), its margin turns sharply negative for Bengali (<span class="highlight-red">-0.256</span>) and collapses for Tamil (<span class="highlight-red">-0.489</span>). Consequently, Rank-1 accuracy falls to <strong>36.7%</strong> in Tamil—worse than random guessing across semantically proximal categories.</li>
  <li><strong>Robust Cross-Lingual Alignment in E5-Small:</strong> <code>multilingual-e5-small</code> exhibits uniform semantic compression across all three Indic languages, sustaining <i>S</i><sub>parallel</sub> ≥ 0.874 and yielding <strong>100%</strong> Rank-1 accuracy in Hindi and Bengali, and <strong>93.3%</strong> in Tamil.</li>
</ul>

<h3>4.4 Distribution Analysis & Vector Space Collapse</h3>
<div class="img-container">
  <img src="results/chart2_similarity_distribution.png" style="max-height: 180px;">
  <div class="caption">Figure 2: Distribution of Parallel vs. Unrelated Cosine Similarities across MiniLM and E5-Small (Cell 7).</div>
</div>
<p>
Figure 2 illustrates the distribution of cosine similarity scores for both models:
</p>
<ul>
  <li><strong>MiniLM-Multilingual (Left):</strong> Exhibits severe bimodal separation failure. The distribution of unrelated same-language pairs spans an excessively broad range (0.2 to 0.9), with unrelated similarity significantly higher than parallel translation similarity for low-resource scripts.</li>
  <li><strong>Multilingual-E5-Small (Right):</strong> Demonstrates consistent alignment where true parallel pairs form a tight distribution centered around 0.88, cleanly separated from within-language distractors.</li>
</ul>

<h3>4.5 The "Hubness" Problem & Script Anisotropy</h3>
<div class="callout">
  <div class="callout-title">Theoretical Root Cause: Language Identity Domination</div>
  In MiniLM's latent embedding space, vectors for Dravidian and Eastern Indo-Aryan sentences are clustered together in a narrow cone governed by <strong>script-level token embeddings</strong> rather than semantic intent. Two completely unrelated Tamil sentences ("How do I apply for crop insurance?" and "Which counter verifies land ownership?") yield a high cosine similarity of <strong>0.781</strong> simply because both are written in Tamil script. Conversely, the true English translation pair yields only <strong>0.292</strong> because the cross-lingual bridge was never sufficiently populated during fine-tuning.
</div>

<hr>

<h2>5. Root-Cause Investigation: UTF-8 Byte Fragmentation in BPE</h2>
<h3>5.1 Unicode Representation & Byte Encoding</h3>
<p>
To uncover the structural cause of BPE's 7.4x token inflation, we performed low-level inspection of raw byte buffers emitted by <code>cl100k_base</code>. International characters are encoded via the <strong>UTF-8 variable-length standard</strong>:
</p>
<ul>
  <li><strong>Standard ASCII / English:</strong> Occupies exactly <strong>1 byte</strong> (0x00 to 0x7F). Every English letter maps directly to a 1-byte token in the BPE base table.</li>
  <li><strong>Indic Unicode Blocks:</strong> Devanagari (U+0900–U+097F), Bengali (U+0980–U+09FF), and Tamil (U+0B80–U+0BFF) require <strong>3 bytes</strong> per character in UTF-8 (starting with byte 0xE0).</li>
</ul>
<p>
When a subword tokenizer has not merged these 3-byte sequences during training, it falls back to emitting <em>isolated, incomplete byte fragments</em>.
</p>

<h3>5.2 Empirical Breakdown: Top-5 Fragmented Sentences</h3>
<p class="caption">Table 4: Detailed UTF-8 byte fragmentation analysis in the top-5 worst BPE sentences (Notebook Cell 8).</p>
<table>
  <thead>
    <tr>
      <th>Rank & ID</th>
      <th>Language</th>
      <th>BPE Tok</th>
      <th>XLM-R Tok</th>
      <th>Token Premium</th>
      <th>Broken UTF-8 Fragments</th>
      <th>Fragment %</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>#1 | P26</strong></td>
      <td>Tamil</td>
      <td>94</td>
      <td>21</td>
      <td><span class="highlight-red">9.40x</span></td>
      <td>88 / 94</td>
      <td><strong>93.6%</strong></td>
    </tr>
    <tr>
      <td><strong>#2 | P16</strong></td>
      <td>Tamil</td>
      <td>112</td>
      <td>19</td>
      <td><span class="highlight-red">9.33x</span></td>
      <td>104 / 112</td>
      <td><strong>92.9%</strong></td>
    </tr>
    <tr>
      <td><strong>#3 | P30</strong></td>
      <td>Tamil</td>
      <td>84</td>
      <td>13</td>
      <td><span class="highlight-red">9.33x</span></td>
      <td>78 / 84</td>
      <td><strong>92.9%</strong></td>
    </tr>
    <tr>
      <td><strong>#4 | P11</strong></td>
      <td>Tamil</td>
      <td>90</td>
      <td>20</td>
      <td><span class="highlight-red">9.00x</span></td>
      <td>78 / 90</td>
      <td><strong>86.7%</strong></td>
    </tr>
    <tr>
      <td><strong>#5 | P17</strong></td>
      <td>Tamil</td>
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
Examining query <strong>P26</strong> illuminates the mechanical breakdown of BPE tokenization:
</p>
<ul>
  <li><strong>English (10 BPE tokens):</strong> <em>"Which counter verifies land ownership papers for crop loans?"</em></li>
  <li><strong>Tamil (94 BPE tokens vs. 21 XLM-R tokens):</strong> <em>"பயிர் கடனுக்கான நில உரிமை ஆவணங்களை எந்த கவுண்டரில் சரிபார்க்கிறார்கள்?"</em></li>
</ul>
<pre>
# Raw Byte Buffer emitted by BPE (cl100k) for P26:
First 12 tokens: [b'\xe0\xae', b'\xaa', b'\xe0\xae', b'\xaf', b'\xe0\xae\xbf\xe0\xae', b'\xb0', b'\xe0\xaf\x8d', b' \xe0\xae', b'\x95', b'\xe0\xae', b'\x9f', b'\xe0\xae']
-> Broken UTF-8 byte fragments: 88 / 94 (93.6% of tokens fail unicode decoding!)

# Native Syllabic Tokens emitted by SentencePiece (XLM-R) for P26:
First 12 tokens: [' ப', 'யி', 'ர்', ' கட', 'னு', 'க்கான', ' நில', ' உரிமை', ' ஆவண', 'ங்களை', ' எந்த', ' க']
-> Intact morphemic and syllabic subwords; 0% byte fallback.
</pre>

<h3>5.4 Architectural Impact on Transformer Self-Attention</h3>
<p>
The fact that <strong>93.6%</strong> of tokens in Tamil BPE represent broken byte fragments has severe consequences on transformer execution:
</p>
<ol>
  <li><strong>Quadratic Attention FLOPs Explosion:</strong> Full self-attention scales quadratically with sequence length: <i>O</i>(<i>L</i><sup>2</sup> · <i>d</i>). Expanding token count by 7.4x expands attention computation by (7.4)<sup>2</sup> ≈ <strong>54.8x</strong>!</li>
  <li><strong>Context Window Starvation:</strong> An 8,192-token context window holds ~6,200 English words, but chokes down to fewer than <strong>850 words</strong> in Tamil.</li>
  <li><strong>Degraded Reasoning & Chain-of-Thought:</strong> Autoregressive transformers must predict characters byte-by-byte. A 200-token budget yields ~150 words in English, but only ~25 words in Tamil, causing premature truncation.</li>
</ol>

<hr>

<h2>6. Production Architectural Recommendations</h2>
<ul>
  <li><strong>Rule 1 (Tokenizer Selection):</strong> Strictly reject raw BPE tokenizers for Indic interfaces. Mandate tokenizers trained with multilingual unigram vocabularies (e.g., XLM-RoBERTa, Gemma-2, Sarvam/Airavata).</li>
  <li><strong>Rule 2 (Embedding Architecture):</strong> Never deploy <code>MiniLM-Multilingual</code> for cross-lingual Dravidian or Eastern Indo-Aryan retrieval without explicit re-alignment fine-tuning. Mandate contrastive models such as <code>multilingual-e5-small</code> or <code>BGE-M3</code>.</li>
  <li><strong>Rule 3 (Asymmetric Translation-Assisted RAG):</strong> In enterprise environments constrained to BPE-based proprietary LLM APIs, implement an edge-translation layer: translate Indic queries to English prior to vector search and LLM synthesis, reducing API costs by up to 73%.</li>
  <li><strong>Rule 4 (Dynamic Inference Pricing):</strong> Public sector AI gateways must normalize token quotas across languages to avoid economically penalizing regional-language citizens.</li>
</ul>

<hr>

<h2>7. Summary of Architectural Takeaways for Viva</h2>
<ol>
  <li><strong>What is the "Indic Token Tax" and what causes it mechanically?</strong><br>
  <em>Answer:</em> It is the structural inflation in token count (5x–9.4x) suffered by Indic scripts in Latin-centric tokenizers like BPE (cl100k). It is caused by the absence of multi-byte merge rules in the BPE vocabulary for 3-byte UTF-8 Indic characters, forcing the tokenizer to emit raw single-byte fragments.</li>
  <li><strong>Why does MiniLM fail on Bengali and Tamil while succeeding on Hindi?</strong><br>
  <em>Answer:</em> MiniLM was fine-tuned primarily on high-resource parallel corpora (Hindi, European languages) and under-represents Dravidian and Eastern Indo-Aryan languages. In its latent space, Bengali and Tamil suffer from geometric anisotropy (the "Hubness" problem), where vectors cluster based on script rather than semantic intent, yielding negative separation margins (-0.256 and -0.489).</li>
  <li><strong>Why does SentencePiece (XLM-R) achieve near-parity across languages?</strong><br>
  <em>Answer:</em> SentencePiece uses a 250,000-token Unigram Language Model vocabulary trained on balanced multi-corpus data. It recognizes complete multi-byte characters and syllabic conjuncts as single tokens, resulting in a flat 1.18x–1.28x token premium.</li>
  <li><strong>What does a negative cross-lingual margin indicate mathematically?</strong><br>
  <em>Answer:</em> A negative margin (Δ = <i>S</i><sub>parallel</sub> - <i>S</i><sub>unrelated</sub> &lt; 0) means that unrelated queries within the same script have higher cosine similarity than true parallel translations in English. This guarantees false positive retrieval and ranking failures in cross-lingual search.</li>
  <li><strong>Beyond pricing, how does token inflation degrade model capability?</strong><br>
  <em>Answer:</em> It increases transformer self-attention compute by <i>O</i>(<i>L</i><sup>2</sup>) (up to 55x), inflates Key-Value cache memory consumption by 7.4x, chokes effective context window capacity by ~85%, and impairs chain-of-thought reasoning depth.</li>
</ol>

<hr>

<div class="callout" style="background-color: #f6f8fa; border-left: 3.5px solid #0d2137;">
  <strong>Project Source Code & Reproduction Environment:</strong><br>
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
