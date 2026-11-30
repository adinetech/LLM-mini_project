import html
import os
import shutil
import subprocess
import tempfile
import fitz
import pandas as pd


def build_appendix_rows(dataset_path="data/dataset.csv"):
    """Load the 30 parallel queries across all 4 languages from dataset.csv for Appendix A."""
    if not os.path.exists(dataset_path):
        return ""
    df = pd.read_csv(dataset_path)
    rows_html = []
    for _, row in df.iterrows():
        q_id = html.escape(str(row["id"]))
        intent = html.escape(str(row["intent"]))
        en_text = html.escape(str(row["en"]))
        hi_text = html.escape(str(row["hi"]))
        bn_text = html.escape(str(row["bn"]))
        ta_text = html.escape(str(row["ta"]))
        rows_html.append(
            f"<tr><td><strong>{q_id}</strong><br><span class=\"pill\">{intent}</span></td>"
            f"<td>{en_text}</td>"
            f"<td><strong>HI:</strong> {hi_text}<br><strong>BN:</strong> {bn_text}<br><strong>TA:</strong> {ta_text}</td></tr>"
        )
    return "\n".join(rows_html)


TEAM_ROWS_FULL = """      <tr><td>1</td><td><strong>Swaraj Wattamwar</strong></td><td><code>150096724157</code></td></tr>
      <tr><td>2</td><td><strong>Adine Vikash J</strong></td><td><code>150046724002</code></td></tr>
      <tr><td>3</td><td><strong>Ved Naik</strong></td><td><code>150096725163</code></td></tr>
      <tr><td>4</td><td><strong>Sameer Rathod</strong></td><td><code>150096724117</code></td></tr>"""

TEAM_ROWS_ADINE = """      <tr><td>1</td><td><strong>Adine Vikash J</strong></td><td><code>150046724002</code></td></tr>"""


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  @page {
    size: A4;
    margin: 20mm 19mm 22mm 19mm;
  }
  * {
    box-sizing: border-box;
  }
  body {
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
    font-size: 11.2pt;
    line-height: 1.64;
    color: #1e293b;
    margin: 0;
    padding: 0;
  }
  .cover-banner {
    border-top: 4px solid #1d4ed8;
    padding-top: 12px;
    margin-bottom: 14px;
  }
  .eyebrow {
    font-size: 8.5pt;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #1d4ed8;
    margin-bottom: 6px;
  }
  h1 {
    font-size: 20pt;
    line-height: 1.22;
    margin: 0 0 8px 0;
    font-weight: 800;
    color: #0f172a;
  }
  .subtitle {
    font-size: 10.5pt;
    color: #475569;
    margin: 0 0 14px 0;
    line-height: 1.42;
  }
  .meta-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 8px 16px;
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-left: 4px solid #1d4ed8;
    border-radius: 6px;
    padding: 11px 14px;
    margin-bottom: 14px;
    font-size: 9pt;
    line-height: 1.45;
  }
  .meta-item strong {
    color: #0f172a;
    display: block;
    font-size: 8pt;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    color: #64748b;
  }
  .meta-full {
    grid-column: 1 / -1;
  }
  .team-card {
    background: #ffffff;
    border: 1px solid #cbd5e1;
    border-radius: 6px;
    padding: 10px 14px;
    margin-bottom: 14px;
    break-inside: avoid;
  }
  .team-title {
    font-size: 8.5pt;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: #0f172a;
    margin-bottom: 6px;
  }
  .team-table {
    margin: 0;
    font-size: 9pt;
  }
  .team-table th, .team-table td {
    padding: 5px 8px;
  }
  .toc-box {
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 6px;
    padding: 10px 14px;
    margin-bottom: 16px;
    font-size: 9pt;
    line-height: 1.5;
    break-inside: avoid;
  }
  .toc-title {
    font-weight: 700;
    font-size: 9.5pt;
    color: #0f172a;
    margin-bottom: 5px;
    border-bottom: 1px solid #e2e8f0;
    padding-bottom: 4px;
  }
  h2 {
    font-size: 13.5pt;
    line-height: 1.28;
    margin: 20px 0 8px 0;
    font-weight: 700;
    color: #0f172a;
    border-bottom: 2px solid #e2e8f0;
    padding-bottom: 4px;
    break-after: avoid;
  }
  h3 {
    font-size: 11pt;
    line-height: 1.3;
    margin: 14px 0 5px 0;
    font-weight: 700;
    color: #1e293b;
    break-after: avoid;
  }
  h4 {
    font-size: 10pt;
    line-height: 1.3;
    margin: 10px 0 4px 0;
    font-weight: 700;
    color: #334155;
    break-after: avoid;
  }
  p {
    margin: 0 0 8px 0;
    text-align: justify;
  }
  ul, ol {
    margin: 4px 0 10px 20px;
    padding: 0;
  }
  li {
    margin-bottom: 4px;
    line-height: 1.46;
  }
  table {
    width: 100%;
    border-collapse: collapse;
    margin: 8px 0 12px 0;
    font-size: 9.1pt;
    line-height: 1.40;
  }
  thead {
    display: table-header-group;
  }
  tr {
    break-inside: avoid;
  }
  th, td {
    border: 1px solid #cbd5e1;
    padding: 6.2px 8px;
    text-align: left;
    vertical-align: top;
  }
  th {
    background-color: #f1f5f9;
    font-weight: 700;
    color: #0f172a;
  }
  tbody tr:nth-child(even) td {
    background-color: #f8fafc;
  }
  .caption {
    font-size: 8.4pt;
    font-style: italic;
    color: #475569;
    margin-top: 4px;
    margin-bottom: 6px;
    text-align: center;
    break-after: avoid;
  }
  pre {
    font-family: "SFMono-Regular", Consolas, "Liberation Mono", Menlo, monospace;
    font-size: 7.9pt;
    line-height: 1.38;
    background-color: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 6px;
    padding: 9px 11px;
    margin: 8px 0 12px 0;
    white-space: pre-wrap;
    word-break: break-word;
    break-inside: avoid;
  }
  code {
    font-family: "SFMono-Regular", Consolas, "Liberation Mono", Menlo, monospace;
    font-size: 8.5pt;
    background-color: #f1f5f9;
    padding: 1px 4px;
    border-radius: 3px;
    color: #0f172a;
  }
  .formula-box {
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 6px;
    padding: 8px 12px;
    margin: 8px 0 10px 0;
    text-align: center;
    font-family: "SFMono-Regular", Consolas, monospace;
    font-size: 8.8pt;
    line-height: 1.55;
    break-inside: avoid;
  }
  .callout {
    background-color: #eff6ff;
    border: 1px solid #bfdbfe;
    border-left: 4px solid #1d4ed8;
    border-radius: 6px;
    padding: 9px 12px;
    margin: 10px 0 12px 0;
    font-size: 9.2pt;
    line-height: 1.44;
    break-inside: avoid;
  }
  .callout-title {
    font-weight: 700;
    color: #1e40af;
    margin-bottom: 3px;
  }
  .figure-card {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 6px;
    padding: 10px;
    margin: 10px 0 14px 0;
    text-align: center;
    break-inside: avoid;
  }
  .figure-card img {
    display: block;
    width: 100%;
    max-width: 100%;
    height: auto;
    margin: 0 auto 6px auto;
  }
  .highlight-red {
    color: #b91c1c;
    font-weight: 700;
  }
  .highlight-green {
    color: #15803d;
    font-weight: 700;
  }
  .pill {
    display: inline-block;
    background: #eef2ff;
    color: #3730a3;
    border-radius: 4px;
    padding: 1px 5px;
    font-size: 7.8pt;
    font-weight: 600;
    white-space: nowrap;
  }
  .compact-table {
    font-size: 9.0pt;
    line-height: 1.38;
    margin: 6px 0 10px 0;
  }
  .compact-table th, .compact-table td {
    padding: 5.5px 7px;
  }
  .page-break {
    break-before: page;
  }
  a {
    color: #1d4ed8;
    text-decoration: underline;
    word-break: break-all;
  }
</style>
</head>
<body>

<!-- COVER HEADER & METADATA -->
<div class="cover-banner">
  <div class="eyebrow">Stonebridge Engineering College — LLM &amp; Multilingual NLP Case Study 85</div>
  <h1>Technical Evaluation Report:<br>Multilingual Tokenization Efficiency, Cross-Lingual Alignment, &amp; the Indic Token Tax</h1>
  <p class="subtitle">Empirical Benchmarking of Subword Tokenizers, Inference Cost Economics, Dense Cross-Lingual Semantic Retrieval, and UTF-8 Byte Fragmentation Across Indian Languages</p>
</div>

<div class="meta-grid">
  <div class="meta-item">
    <strong>Course</strong>
    LLM &amp; Multilingual Natural Language Processing
  </div>
  <div class="meta-item">
    <strong>Academic Term</strong>
    Academic Year 2025–2026
  </div>
  <div class="meta-item meta-full">
    <strong>Interactive Google Colab Notebook</strong>
    <a href="https://colab.research.google.com/drive/1dwSxuGSHwO1t9HedjU5-ZbxrldAT24oa?usp=sharing">https://colab.research.google.com/drive/1dwSxuGSHwO1t9HedjU5-ZbxrldAT24oa?usp=sharing</a>
  </div>
  <div class="meta-item meta-full">
    <strong>GitHub Repository</strong>
    <a href="https://github.com/adinetech/LLM-mini_project">https://github.com/adinetech/LLM-mini_project</a>
  </div>
</div>

<div class="team-card">
  <div class="team-title">__TEAM_TITLE__</div>
  <table class="team-table">
    <thead>
      <tr>
        <th style="width: 8%;">#</th>
        <th style="width: 52%;">Student Name</th>
        <th style="width: 40%;">Roll Number</th>
      </tr>
    </thead>
    <tbody>
__TEAM_ROWS__
    </tbody>
  </table>
</div>

<div class="toc-box">
  <div class="toc-title">Report Contents</div>
  <strong>Executive Summary</strong> — Two-layer problem framing &amp; principal empirical findings<br>
  <strong>Section 1</strong> — Experimental Dataset, Script Diversity, &amp; Quantitative Metrics<br>
  <strong>Section 2</strong> — Subword Tokenizer Architecture &amp; Compression Benchmarking<br>
  <strong>Section 3</strong> — Financial Modeling, Multi-Tier Scale Projections, &amp; the Indic Token Tax<br>
  <strong>Section 4</strong> — Cross-Lingual Embedding Alignment, Retrieval Ranking, &amp; Anisotropy<br>
  <strong>Section 5</strong> — Root-Cause UTF-8 Byte Fragmentation &amp; Transformer Compute Impact<br>
  <strong>Section 6</strong> — Reproducible Software Architecture &amp; Interactive Streamlit Dashboard<br>
  <strong>Section 7</strong> — Production Design Patterns &amp; Viva Defense Guide<br>
  <strong>Appendix A</strong> — Complete 30-Query Citizen-Service Corpus Reference
</div>

<div class="page-break"></div>

<h2>Executive Summary</h2>
<p>
This technical evaluation report presents an end-to-end empirical investigation of multilingual Large Language Model (LLM) infrastructure when deployed across major Indian languages. As conversational assistants and semantic search engines are adopted across public-facing Digital Public Infrastructure (DPI)—including agricultural advisory portals, fisheries licensing systems, and rural welfare grievance desks—they must serve citizens reliably in regional scripts rather than assuming English fluency. Yet despite being marketed as broadly multilingual, widely used subword tokenizers and dense embedding encoders exhibit sharp structural inequities when processing non-Latin scripts.
</p>
<p>
Our investigation isolates failures across two distinct architectural layers of a production multilingual AI pipeline:
</p>
<ol>
  <li><strong>The Lexical / Tokenizer Layer:</strong> Before a Transformer processes a single neuron activation, raw UTF-8 text must be segmented into integer token IDs. When a tokenizer's merge table is dominated by English and Latin web corpora, Indic scripts suffer extreme token inflation—termed the <em>"Indic Token Tax"</em>—alongside invalid UTF-8 byte-fallback fragmentation, inflated API inference billing, quadratic attention overhead, and severe context-window starvation.</li>
  <li><strong>The Semantic / Embedding Layer:</strong> In cross-lingual Retrieval-Augmented Generation (RAG) and FAQ search, a sentence encoder must map identical meanings across languages into adjacent coordinates in a shared vector space. When an encoder lacks robust cross-lingual alignment for lower-resource scripts, queries cluster around surface alphabet identity rather than underlying intent, causing semantic retrieval accuracy to collapse.</li>
</ol>
<p>
To measure both layers under strictly controlled conditions, we executed a four-stage empirical benchmark over a 30-query parallel citizen-service corpus spanning four languages—<strong>English (en)</strong>, <strong>Hindi (hi)</strong>, <strong>Bengali (bn)</strong>, and <strong>Tamil (ta)</strong>—and three administrative intent categories: <em>Scheme enquiry</em>, <em>Status complaint</em>, and <em>Office lookup</em>.
</p>
<p>
Summary of principal empirical findings:
</p>
<ul>
  <li><strong>Severe BPE Token Inflation:</strong> Compared to the English baseline (10.77 tokens/sentence), BPE <code>cl100k_base</code> inflates Hindi by <strong>5.03x</strong> (53.53 tokens), Bengali by <strong>5.94x</strong> (63.77 tokens), and Tamil by <strong>7.40x</strong> (78.80 tokens), peaking at <strong>9.40x</strong> on individual queries. SentencePiece (<code>xlm-roberta-base</code>) preserves near-parity at <strong>1.18x–1.28x</strong>.</li>
  <li><strong>Compounded API Surcharges:</strong> At 50,000 queries/month, Tamil input tokenization costs $9.85/month under BPE versus $1.35/month for English—a <strong>+630% surcharge</strong> (+₹714.35/month). Under SentencePiece, Tamil costs just $1.98/month (+₹29.40 over English).</li>
  <li><strong>Cross-Lingual Collapse in MiniLM:</strong> While accurate on Hindi (Rank-1 accuracy 100.0%, margin +0.597), <code>MiniLM-Multilingual</code> collapses on Bengali (Rank-1 accuracy <strong>56.7%</strong>, margin <strong>-0.256</strong>) and Tamil (Rank-1 accuracy <strong>36.7%</strong>, margin <strong>-0.489</strong>), scoring unrelated same-script pairs higher than true translations. <code>Multilingual-E5-Small</code> restores positive separation margins (+0.065 to +0.109) and achieves <strong>100.0%</strong> Rank-1 accuracy in Hindi and Bengali and <strong>93.3%</strong> in Tamil.</li>
  <li><strong>Acute UTF-8 Byte Fragmentation:</strong> Across the five worst Tamil queries under BPE, <strong>86.7% to 94.3%</strong> of all emitted tokens are incomplete UTF-8 byte fragments, magnifying Transformer self-attention FLOPs by roughly <strong>54.8x</strong> and shrinking an 8,192-token context window by ~85%.</li>
</ul>

<h2>1. Experimental Dataset &amp; Evaluation Methodology</h2>
<h3>1.1 Motivation for Controlled Parallel Benchmarking</h3>
<p>
A common flaw in ad-hoc multilingual benchmarking is comparing unrelated text samples across languages (for example, evaluating English Wikipedia paragraphs alongside regional news headlines). Such comparisons conflate linguistic differences with variations in topic, vocabulary difficulty, and sentence length. To isolate pure tokenizer and embedding behavior, our study employs a <strong>strictly parallel corpus design</strong>: every test item expresses the exact same citizen question across all four languages. Any observed divergence in token count, monthly API cost, or retrieval score is therefore caused directly by script encoding, tokenizer vocabulary coverage, and cross-lingual vector alignment.
</p>

<h3>1.2 Citizen-Service Parallel Corpus Architecture</h3>
<p>
The benchmark corpus (<code>dataset.csv</code>, shape 30 × 6 with columns <code>id</code>, <code>intent</code>, <code>en</code>, <code>hi</code>, <code>bn</code>, <code>ta</code>) models realistic citizen requests submitted to Indian rural welfare, agriculture, and fisheries service portals. The 30 queries (<code>P1</code>–<code>P30</code>) are evenly stratified into three operational intent classes (10 queries each):
</p>
<ul>
  <li><strong>Scheme enquiry (10 queries):</strong> Citizens asking about eligibility rules, documentation checklists, and subsidy percentages for welfare schemes such as crop insurance, solar irrigation pumps, Kisan Credit Cards, and drip irrigation.</li>
  <li><strong>Status complaint (10 queries):</strong> Citizens reporting delayed boat engine subsidies, reduced account disbursements, biometric voucher failures, flood compensation delays, and rejected diesel claims.</li>
  <li><strong>Office lookup (10 queries):</strong> Citizens locating physical service desks—fishing licence offices, soil testing centres, veterinary dispensaries, land verification counters, and cyclone relief officers.</li>
</ul>

<p class="caption">Table 1: Representative parallel queries across all three administrative intents in <code>dataset.csv</code>.</p>
<table>
  <thead>
    <tr>
      <th style="width: 15%;">ID &amp; Intent</th>
      <th style="width: 30%;">English (en)</th>
      <th style="width: 55%;">Indic Translations (hi / bn / ta)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>P1</strong><br><span class="pill">Scheme enquiry</span></td>
      <td>How do I apply for crop insurance?</td>
      <td><strong>HI:</strong> फसल बीमा के लिए आवेदन कैसे करें?<br><strong>BN:</strong> ফসল বীমার জন্য কীভাবে আবেদন করব?<br><strong>TA:</strong> பயிர் காப்பீட்டுக்கு எப்படி விண்ணப்பிக்கலாம்?</td>
    </tr>
    <tr>
      <td><strong>P16</strong><br><span class="pill">Status complaint</span></td>
      <td>The subsidy amount credited to my account is less than approved.</td>
      <td><strong>HI:</strong> मेरे खाते में जमा सब्सिडी राशि स्वीकृत राशि से कम है।<br><strong>BN:</strong> আমার অ্যাকাউন্টে জমা হওয়া ভর্তুকির পরিমাণ অনুমোদিত পরিমাণের চেয়ে কম।<br><strong>TA:</strong> எனது கணக்கில் வரவு வைக்கப்பட்ட மானியத் தொகை அனுமதிக்கப்பட்டதை விட குறைவாக உள்ளது.</td>
    </tr>
    <tr>
      <td><strong>P26</strong><br><span class="pill">Office lookup</span></td>
      <td>Which counter verifies land ownership papers for crop loans?</td>
      <td><strong>HI:</strong> फसल ऋण के लिए भूमि स्वामित्व दस्तावेजों का सत्यापन किस काउंटर पर होता है?<br><strong>BN:</strong> ফসল ঋণের জন্য জমির মালিকানার নথি কোন কাউন্টারে যাচাই করা হয়?<br><strong>TA:</strong> பயிர் கடனுக்கான நில உரிமை ஆவணங்களை எந்த கவுண்டரில் சரிபார்க்கிறார்கள்?</td>
    </tr>
    <tr>
      <td><strong>P28</strong><br><span class="pill">Office lookup</span></td>
      <td>Who is the contact officer for coastal cyclone compensation?</td>
      <td><strong>HI:</strong> तटीय चक्रवात मुआवजे के लिए संपर्क अधिकारी कौन हैं?<br><strong>BN:</strong> উপকূলীয় ঘূর্ণিঝড়ের ক্ষতিপূরণের জন্য যোগাযোগের কর্মকর্তা কে?<br><strong>TA:</strong> கடலோர புயல் இழப்பீட்டிற்கான தொடர்பு அதிகாரி யார்?</td>
    </tr>
  </tbody>
</table>

<h3>1.3 Linguistic &amp; Script Diversity</h3>
<p>
The four target languages were chosen to test distinct writing systems, language families, and morphological patterns:
</p>
<ul>
  <li><strong>English (<code>en</code>):</strong> Analytic Germanic language written in the 26-letter Latin alphabet with space-delimited word boundaries and 1-byte ASCII encoding. Serves as the <code>1.00x</code> baseline.</li>
  <li><strong>Hindi (<code>hi</code>):</strong> Indo-Aryan language written in the <em>Devanagari</em> abugida script, featuring consonant bases modified by dependent vowel marks (<em>matras</em>) and conjunct ligatures, encoded in 3-byte UTF-8 sequences.</li>
  <li><strong>Bengali (<code>bn</code>):</strong> Eastern Indo-Aryan language written in the <em>Bengali-Assamese</em> abugida script, notable for frequent stacked consonant conjuncts and 3-byte UTF-8 characters.</li>
  <li><strong>Tamil (<code>ta</code>):</strong> Southern Dravidian language written in the <em>Tamil</em> script. Unlike Indo-Aryan languages, Tamil is strongly <strong>agglutinative</strong>: tense markers, case endings, and postpositions fuse directly onto root stems, creating long compound words that rarely appear intact in English-dominated subword vocabularies.</li>
</ul>

<h3>1.4 Quantitative Evaluation Metrics</h3>
<p>
For every sentence <i>s</i><sub><i>i,l</i></sub> (query index <i>i</i> ∈ {1..30}, language <i>l</i> ∈ {en, hi, bn, ta}) and tokenizer <i>T</i>, we record:
</p>
<ul>
  <li><strong>Token Count (<i>N</i><sub>tok</sub>):</strong> Number of subword or byte tokens emitted for <i>s</i><sub><i>i,l</i></sub> with <code>add_special_tokens=False</code> so boundary tokens (<code>[CLS]</code>, <code>&lt;s&gt;</code>) do not skew short-query ratios.</li>
  <li><strong>Characters-per-Token (<i>C/T</i>):</strong> <code>len(text) / N_tok</code>. Values ≥ 3.0 reflect word/stem-level compression; values &lt; 1.0 prove that single Unicode characters are being split across multiple token IDs.</li>
  <li><strong>Bytes-per-Token (<i>B/T</i>):</strong> <code>len(text.encode("utf-8")) / N_tok</code>. Quantifies raw compression efficiency across UTF-8 byte streams.</li>
  <li><strong>Token Premium (TP):</strong> <i>N</i>(<i>s</i><sub><i>i,l</i></sub>, <i>T</i>) / <i>N</i>(<i>s</i><sub><i>i</i>,en</sub>, <i>T</i>). Expresses the token inflation factor relative to the exact English translation on the same tokenizer.</li>
  <li><strong>Cosine Similarity &amp; Separation Margin (Δ):</strong> On <i>L</i><sub>2</sub>-normalized embeddings (||<b>u</b>||<sub>2</sub> = 1), cosine similarity equals the dot product <b>u</b> · <b>v</b>. We compare mean parallel similarity <i>S̄</i><sub>parallel</sub> (30 true translations) against mean unrelated within-language similarity <i>S̄</i><sub>unrelated</sub> (435 upper-triangular pairs per language), defining Margin Δ = <i>S̄</i><sub>parallel</sub> − <i>S̄</i><sub>unrelated</sub>.</li>
  <li><strong>Rank-1 &amp; Rank-3 Accuracy:</strong> Percentage of the 30 Indic queries whose exact English counterpart ranks #1 (Rank-1) or within the top 3 (Rank-3) across the 30-sentence English candidate pool.</li>
</ul>

<h2>2. Tokenizer Architecture &amp; Inefficiency Benchmarking</h2>
<h3>2.1 Architectural Comparison of the Three Tokenizers</h3>
<p>
Subword tokenizers strike a balance between character-level sequences (tiny vocabulary, very long sequences) and whole-word dictionaries (huge vocabulary, out-of-vocabulary failures). However, the training algorithm and corpus balance dictate how fairly non-Latin scripts are treated:
</p>

<p class="caption">Table 2: Structural comparison of the three evaluated subword tokenizers.</p>
<table>
  <thead>
    <tr>
      <th style="width: 22%;">Property</th>
      <th style="width: 26%;">BPE (<code>cl100k_base</code>)</th>
      <th style="width: 28%;">SentencePiece (<code>xlm-roberta-base</code>)</th>
      <th style="width: 24%;">WordPiece (<code>mBERT</code>)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Algorithm</strong></td>
      <td>Byte-level Byte-Pair Encoding</td>
      <td>Unigram Language Model</td>
      <td>Likelihood-based WordPiece</td>
    </tr>
    <tr>
      <td><strong>Model Ecosystem</strong></td>
      <td>OpenAI GPT-3.5 / GPT-4 (<code>tiktoken</code>)</td>
      <td>XLM-RoBERTa (100 languages)</td>
      <td>Multilingual BERT (104 languages)</td>
    </tr>
    <tr>
      <td><strong>Vocab Size</strong></td>
      <td>~100,000 tokens</td>
      <td>250,000 tokens</td>
      <td>~119,547 tokens</td>
    </tr>
    <tr>
      <td><strong>Boundary Convention</strong></td>
      <td>Leading space merged into byte token</td>
      <td><code>▁</code> prefix for word boundaries</td>
      <td><code>##</code> prefix for subword continuations</td>
    </tr>
    <tr>
      <td><strong>Fallback &amp; Indic Bias</strong></td>
      <td>Raw UTF-8 byte fallback; heavily English-skewed merges</td>
      <td>Temperature-sampled multilingual training; rich Indic syllabic tokens</td>
      <td>Balanced Wikipedia pre-training; moderate Indic coverage</td>
    </tr>
  </tbody>
</table>

<p>
In <strong>BPE</strong>, tokenization begins with 256 single-byte tokens and iteratively merges the most frequent adjacent byte pairs observed in training text. When a script like Tamil or Bengali makes up a tiny fraction of the training corpus, its multi-byte sequences fail to accumulate enough merge frequency, leaving them stranded near the raw byte level. By contrast, <strong>SentencePiece Unigram LM</strong> starts with an oversized candidate symbol set derived from temperature-upsampled multilingual data and iteratively prunes only those subwords whose removal minimally increases overall corpus perplexity—preserving intact Indic syllables and suffixes.
</p>

<h3>2.2 Measured Empirical Tokenization Metrics</h3>
<p>
Table 3 reports the mean tokenization statistics across all 30 parallel queries (Cell 3 of <code>llm_project.ipynb</code> and <code>results/token_metrics.csv</code>).
</p>
<p class="caption">Table 3: Empirical tokenization metrics measured across 30 parallel queries per language.</p>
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
  <li><strong>Sub-Character Compression Inversion in BPE:</strong> In English, BPE averages 5.19 characters per token. In Hindi, this plunges 5x to 1.01 characters/token. In Bengali (<strong>0.81</strong>) and Tamil (<strong>0.73</strong>), <i>C/T</i> drops strictly below 1.0, proving that BPE spends more than one token on average just to represent a single Unicode character.</li>
  <li><strong>Syllable-Level Compression in SentencePiece:</strong> Under XLM-R, bytes per token climbs to <strong>9.41</strong> for Hindi, <strong>8.49</strong> for Bengali, and <strong>10.11</strong> for Tamil. Because every Indic code point occupies 3 UTF-8 bytes, 10.11 bytes/token confirms that XLM-R packs 3 to 4 Indic characters (complete syllables and agglutinative suffixes) into each token.</li>
  <li><strong>WordPiece as an Intermediate Baseline:</strong> mBERT holds a steady ~2.0x token premium across Hindi (1.99x), Bengali (2.11x), and Tamil (2.12x)—avoiding BPE's byte-fallback collapse, yet still consuming roughly 50%–60% more tokens than XLM-R due to its smaller 119.5k shared vocabulary.</li>
</ul>

<h3>2.4 Visual Token Premium Comparison</h3>
<div class="figure-card">
  <img src="results/chart1_token_premium.png">
  <div class="caption">Figure 1: Mean Token Premium (Language Tokens / English Tokens) across the 30-query parallel benchmark.</div>
</div>
<p>
Figure 1 illustrates the stark bifurcation across tokenizer families. Against the dashed <code>1.00x</code> English baseline, SentencePiece tracks close to parity across all scripts (<code>1.18x</code>–<code>1.28x</code>), WordPiece forms a flat ~<code>2.0x</code> tier, and BPE escalates steeply from <code>5.03x</code> (Hindi) to <code>5.94x</code> (Bengali) and <code>7.40x</code> (Tamil).
</p>

<h2>3. Financial Modeling &amp; Economic Viability: "The Indic Token Tax"</h2>
<h3>3.1 Cost Modeling Formulation &amp; Worked Calculation</h3>
<p>
Because commercial LLM providers charge strictly per million tokens consumed rather than per user message, subword inflation translates directly into an economic penalty on regional-language applications. Following <code>cost_model.py</code> (and Notebook Cell 5), we evaluate a service handling <i>Q</i> = 50,000 queries/month at <i>P</i><sub>1M</sub> = $2.50 per 1,000,000 tokens (₹84.00/USD):
</p>
<div class="formula-box">
Monthly Tokens = round(<i>N̄</i><sub>tok</sub> × 50,000)<br>
C<sub>monthly</sub> (USD) = (Monthly Tokens / 1,000,000) × $2.50<br>
Extra Cost vs English (INR) = (C<sub>lang</sub> − C<sub>en</sub>) × 84.0
</div>
<p>
<strong>Worked Example (BPE Tamil vs. English):</strong> On <code>cl100k_base</code>, 50,000 English queries at 10.77 tokens/query require 538,333 tokens ($1.35/month). The identical 50,000 queries in Tamil at 78.80 tokens/query require 3,940,000 tokens ($9.85/month)—an extra $8.50 (₹714.35/month), or a <strong>+630%</strong> surcharge. On SentencePiece, those same 50,000 Tamil queries require 790,000 tokens ($1.98/month), adding only $0.35 (₹29.40) above English ($1.62/month).
</p>

<h3>3.2 Measured Monthly Cost Comparison (50,000 Queries/Month)</h3>
<p class="caption">Table 4: Monthly API cost projection for 50,000 queries/month at $2.50/1M tokens (<code>results/cost_metrics.csv</code>).</p>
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

<h3>3.3 Multi-Tier Scale Projections &amp; Operational Impact</h3>
<p>
Table 5 scales the measured input-token billing linearly from a 50,000-query pilot to a 500,000-query departmental desk (10x) and a 10,000,000-query state portal (200x), highlighting annual expenditure differences on short user prompts alone:
</p>
<p class="caption">Table 5: Linear scale projection comparing BPE vs. SentencePiece across deployment tiers ($2.50/1M tokens, ₹84/USD).</p>
<table>
  <thead>
    <tr>
      <th>Deployment Tier (Queries / Mo)</th>
      <th>Language</th>
      <th>BPE Monthly</th>
      <th>BPE Annual</th>
      <th>SentencePiece Annual</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Pilot (50,000/mo)</td>
      <td>English</td>
      <td>$1.35 (₹113)</td>
      <td>$16.20 (₹1,361)</td>
      <td>$19.44 (₹1,633)</td>
    </tr>
    <tr>
      <td>Pilot (50,000/mo)</td>
      <td>Tamil</td>
      <td>$9.85 (₹827)</td>
      <td>$118.20 (₹9,929)</td>
      <td>$23.76 (₹1,996)</td>
    </tr>
    <tr>
      <td>Department (500,000/mo)</td>
      <td>English</td>
      <td>$13.50 (₹1,134)</td>
      <td>$162.00 (₹13,608)</td>
      <td>$194.40 (₹16,330)</td>
    </tr>
    <tr>
      <td>Department (500,000/mo)</td>
      <td>Tamil</td>
      <td>$98.50 (₹8,274)</td>
      <td>$1,182.00 (₹99,288)</td>
      <td>$237.60 (₹19,958)</td>
    </tr>
    <tr>
      <td>State Portal (10,000,000/mo)</td>
      <td>English</td>
      <td>$270.00 (₹22,680)</td>
      <td>$3,240.00 (₹2,72,160)</td>
      <td>$3,888.00 (₹3,26,592)</td>
    </tr>
    <tr>
      <td>State Portal (10,000,000/mo)</td>
      <td>Tamil</td>
      <td>$1,970.00 (₹1,65,480)</td>
      <td><strong>$23,640.00 (₹19,85,760)</strong></td>
      <td><strong>$4,752.00 (₹3,99,168)</strong></td>
    </tr>
  </tbody>
</table>

<div class="callout">
  <div class="callout-title">Key Economic Takeaway: Input-Only Lower Bound</div>
  Table 5 captures <em>single-turn input prompts only</em>. In real multi-turn RAG chatbots—where retrieved passages (context) and generated answers (priced 3x–4x higher per output token) are also written in regional scripts—BPE's 5x–7.4x multiplier compounds across every turn, alongside 5x–7.4x faster exhaustion of Tokens-Per-Minute (TPM) API rate quotas.
</div>

<h2>4. Cross-Lingual Embedding Alignment &amp; Semantic Retrieval</h2>
<h3>4.1 Experimental Retrieval Protocol</h3>
<p>
In multilingual RAG deployments, institutional policy documents and FAQ databases are frequently maintained in English while citizens search in Hindi, Bengali, or Tamil. To determine whether dense vector encoders preserve cross-lingual meaning without translation, Cell 6 of <code>llm_project.ipynb</code> benchmarks two widely adopted 384-dimensional, 12-layer sentence encoders:
</p>
<ul>
  <li><strong><code>sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2</code>:</strong> Student Transformer distilled from an English sentence teacher onto a multilingual XLM-RoBERTa initialization using parallel bitext and mean pooling.</li>
  <li><strong><code>intfloat/multilingual-e5-small</code>:</strong> Contrastively pre-trained across 1B+ multilingual text pairs with weak supervision and multi-task fine-tuning. Following E5's symmetric bitext matching convention, all strings across all four languages were encoded with the <code>"query: "</code> prefix and <i>L</i><sub>2</sub>-normalized (<code>normalize_embeddings=True</code>).</li>
</ul>
<p>
Because vectors are unit-normalized, cosine similarity reduces to exact matrix multiplication:
</p>
<ol>
  <li><strong>Unrelated Within-Language Baseline (435 pairs/language):</strong> Computing <code>embs[code] @ embs[code].T</code> and slicing the strict upper triangle (<code>np.triu_indices(30, k=1)</code>, yielding 30 × 29 / 2 = 435 distinct non-identical pairs) measures how tightly unrelated sentences in the same language cluster together.</li>
  <li><strong>Parallel Cross-Lingual Retrieval (30 queries/language):</strong> Computing the 30 × 30 matrix <code>embs[code] @ embs["en"].T</code>. The diagonal entries capture the 30 true translation similarities, while sorting each row in descending order (<code>np.argsort(-sim_matrix[i])</code>) evaluates Rank-1 and Rank-3 exact-match retrieval across the 30 English targets.</li>
</ol>

<h3>4.2 Empirical Retrieval Performance Benchmark</h3>
<p class="caption">Table 6: Cross-lingual retrieval metrics across 30 parallel queries (Notebook Cell 6 / <code>results/embedding_eval_metrics.csv</code>).</p>
<table>
  <thead>
    <tr>
      <th>Model</th>
      <th>Language</th>
      <th>Avg Parallel Sim (vs EN)</th>
      <th>Avg Unrelated Sim (Within Lang)</th>
      <th>Margin (Parallel − Unrelated)</th>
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
<ul>
  <li><strong>MiniLM's Script-Dependent Failure:</strong> On Hindi, MiniLM performs strongly (parallel similarity 0.842 vs. unrelated 0.246, yielding a wide +0.597 separation margin and 100.0% Rank-1 accuracy). However, on Bengali, parallel similarity drops sharply to 0.339 while unrelated same-language pairs rise to 0.594 (margin <strong>-0.256</strong>, Rank-1 accuracy <strong>56.7%</strong>). On Tamil, this inversion becomes catastrophic: true Tamil–English translations score just <strong>0.292</strong> while completely unrelated Tamil queries score <strong>0.781</strong> (margin <strong>-0.489</strong>), collapsing Rank-1 retrieval accuracy to <strong>36.7%</strong>.</li>
  <li><strong>Why E5-Small Succeeds Despite Higher Baseline Similarity:</strong> Contrastively trained E5 embeddings sit inside a narrower angular cone, causing unrelated within-language pairs to score higher on average (0.780–0.810) than MiniLM's Hindi baseline (0.246). Crucially, however, E5-Small keeps true cross-lingual translation pairs consistently higher still (0.874–0.888) with low variance, preserving a clean positive separation margin (+0.065 to +0.109) across all three scripts and delivering <strong>100.0%</strong> Rank-1 accuracy in Hindi and Bengali and <strong>93.3%</strong> in Tamil (<strong>96.7%</strong> Rank-3).</li>
</ul>

<h3>4.4 Similarity Distribution Visualization</h3>
<div class="figure-card">
  <img src="results/chart2_similarity_distribution.png">
  <div class="caption">Figure 2: Density distributions of Parallel (true translation) vs. Unrelated (same-language) cosine similarities (Notebook Cell 7).</div>
</div>
<p>
Figure 2 illustrates the geometric mechanics behind Table 6. In the left histogram (<code>MiniLM-Multilingual</code>), the dark parallel distribution stretches thinly from ~0.1 to ~0.9 and sits heavily to the left of the unrelated curve for Bengali and Tamil. In the right histogram (<code>Multilingual-E5-Small</code>), the parallel distribution forms a tight peak centered near ~0.88 cleanly above the unrelated cluster.
</p>

<h3>4.5 Theoretical Root Cause: Script Anisotropy &amp; "Hubness"</h3>
<div class="callout">
  <div class="callout-title">Language Identity Domination in Distilled Vector Spaces</div>
  Because MiniLM's multilingual distillation relied heavily on high-resource bitext pairs (such as English–Hindi and European languages), lower-resource scripts like Bengali and Tamil lack dense cross-lingual anchors. As a result, MiniLM exhibits geometric <strong>anisotropy</strong>: two unrelated Tamil sentences (e.g., crop insurance vs. land ownership verification) cluster together at <strong>0.781</strong> similarity simply because they share Tamil tokens, while the true English translation sits far away at <strong>0.292</strong>.
</div>

<h2>5. Root-Cause Investigation: UTF-8 Byte Fragmentation in BPE</h2>
<h3>5.1 UTF-8 Variable-Length Byte Structure</h3>
<p>
To explain why BPE <code>cl100k_base</code> emits up to 9.40x more tokens on Tamil than English, Cell 8 of <code>llm_project.ipynb</code> inspects raw byte buffers via <code>bpe_tok.decode_single_token_bytes(tid)</code>. Under the variable-length <strong>UTF-8</strong> encoding standard, different Unicode ranges require different byte widths:
</p>
<p class="caption">Table 7: UTF-8 variable-length byte layout explaining 3-byte Indic expansion.</p>
<table>
  <thead>
    <tr>
      <th>Unicode Range</th>
      <th>Script Coverage</th>
      <th>UTF-8 Bytes / Char</th>
      <th>Lead Byte Signature</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>U+0000</code> – <code>U+007F</code></td>
      <td>Basic Latin / ASCII (English)</td>
      <td><strong>1 byte</strong></td>
      <td><code>0x00</code> – <code>0x7F</code></td>
    </tr>
    <tr>
      <td><code>U+0080</code> – <code>U+07FF</code></td>
      <td>Extended Latin, Greek, Arabic</td>
      <td><strong>2 bytes</strong></td>
      <td><code>0xC2</code> – <code>0xDF</code></td>
    </tr>
    <tr>
      <td><code>U+0800</code> – <code>U+FFFF</code></td>
      <td><strong>Devanagari, Bengali, Tamil</strong></td>
      <td><strong>3 bytes</strong></td>
      <td><code>0xE0</code> (e.g., <code>0xE0 0xAE ..</code>)</td>
    </tr>
    <tr>
      <td><code>U+10000</code> – <code>U+10FFFF</code></td>
      <td>Supplementary / Emoji</td>
      <td><strong>4 bytes</strong></td>
      <td><code>0xF0</code> – <code>0xF4</code></td>
    </tr>
  </tbody>
</table>
<p>
Every English letter fits in 1 byte and matches pre-merged word tokens. By contrast, every Hindi, Bengali, and Tamil character requires <strong>3 bytes</strong>. When BPE lacks merged entries for those 3-byte Indic characters, it splits a single letter across multiple tokens (for example, <code>b'\xe0\xae'</code> followed by <code>b'\xaa'</code>). Calling <code>.decode("utf-8")</code> on each emitted token triggers a <code>UnicodeDecodeError</code>, proving that the token is an incomplete byte fragment rather than a valid character.
</p>

<h3>5.2 Empirical Breakdown: Top-5 Worst Fragmented Sentences</h3>
<p class="caption">Table 8: Top-5 highest token-premium sentences in BPE <code>cl100k_base</code> (Notebook Cell 8 / <code>results/byte_fragmentation_summary.csv</code>).</p>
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

<h3>5.3 Raw Byte Buffer Traces: Case Studies P26 &amp; P17</h3>
<p>
Inspecting the exact byte tokens emitted for <strong>P26</strong> (highest token premium: <code>9.40x</code>) and <strong>P17</strong> (highest broken-fragment ratio: <code>94.3%</code>) confirms how BPE shatters Indic scripts while XLM-R preserves clean syllabic morphemes:
</p>
<pre>=== Case #1: P26 (Office lookup — 9.40x Token Premium) ===
EN (10 BPE tok): Which counter verifies land ownership papers for crop loans?
TA (94 BPE tok, 21 XLM-R tok): பயிர் கடனுக்கான நில உரிமை ஆவணங்களை எந்த கவுண்டரில் சரிபார்க்கிறார்கள்?
BPE first 12 bytes : [b'\xe0\xae', b'\xaa', b'\xe0\xae', b'\xaf', b'\xe0\xae\xbf\xe0\xae', b'\xb0',
                      b'\xe0\xaf\x8d', b' \xe0\xae', b'\x95', b'\xe0\xae', b'\x9f', b'\xe0\xae']
Broken UTF-8 tokens: 88 / 94 (93.6%)
XLM-R first 12 tok : ['▁ப', 'யி', 'ர்', '▁கட', 'னு', 'க்கான', '▁நில', '▁உரிமை', '▁ஆவண', 'ங்களை', '▁எந்த', '▁க']

=== Case #5: P17 (Status complaint — 8.83x Token Premium, 94.3% Broken) ===
EN (12 BPE tok): My diesel subsidy claim for last month was rejected without reason.
TA (106 BPE tok, 20 XLM-R tok): கடந்த மாதத்திற்கான எனது டீசல் மானியக் கோரிக்கை காரணமின்றி நிராகரிக்கப்பட்டது.
BPE first 12 bytes : [b'\xe0\xae', b'\x95', b'\xe0\xae', b'\x9f', b'\xe0\xae', b'\xa8',
                      b'\xe0\xaf\x8d\xe0\xae', b'\xa4', b' \xe0\xae', b'\xae', b'\xe0\xae', b'\xbe']
Broken UTF-8 tokens: 100 / 106 (94.3%)
XLM-R first 12 tok : ['▁கடந்த', '▁மாத', 'த்த', 'ிற்க', 'ான', '▁எனது', '▁டீ', 'சல்', '▁மா', 'னிய', 'க்', '▁கோரிக்கை']</pre>

<h3>5.4 Downstream Architectural Consequences in Transformers</h3>
<ol>
  <li><strong>Quadratic Self-Attention Compute Blowup:</strong> Transformer self-attention scales quadratically with token length <i>L</i>: <i>O</i>(<i>L</i><sup>2</sup> · <i>d</i>). A 7.4x sequence expansion in Tamil scales attention matrix operations by (7.4)<sup>2</sup> ≈ <strong>54.8x</strong>, forcing the model to compute attention weights over raw byte fragments rather than semantic words.</li>
  <li><strong>Effective Context Window Starvation:</strong> Because an 8,192-token context limit counts tokens instead of words, it holds ~6,200 English words but collapses to fewer than ~850 Tamil words under BPE—severely restricting multi-document RAG synthesis.</li>
  <li><strong>KV-Cache Memory &amp; Reasoning Budget Drain:</strong> Every generated token adds Key and Value tensors to GPU memory (7.4x higher KV-cache overhead). Furthermore, a fixed 200-token output cap provides ~150 English words of explanation, but only ~25 Tamil words when emitted 1–2 bytes at a time.</li>
</ol>

<h2>6. Reproducible Software Architecture &amp; Dashboard</h2>
<p>
To convert the notebook experiments into a clean, reproducible software package, the codebase in the repository is structured into eight modular Python files alongside generated datasets and result artifacts:
</p>
<ul>
  <li><code>data_generator.py</code>: Materializes the 30-query parallel corpus into <code>data/dataset.csv</code>.</li>
  <li><code>tokenizer_benchmark.py</code>: Evaluates <code>cl100k_base</code>, <code>xlm-roberta-base</code>, and <code>bert-base-multilingual-cased</code>, exporting <code>results/token_metrics.csv</code> and Figure 1 (<code>results/chart1_token_premium.png</code>).</li>
  <li><code>cost_model.py</code>: Computes monthly token projections, USD/INR cost deltas, and percentage surcharges, exporting <code>results/cost_metrics.csv</code>.</li>
  <li><code>embedding_eval.py</code>: Evaluates cross-lingual separation margins and Rank-1/Rank-3 retrieval accuracies, exporting <code>results/embedding_eval_metrics.csv</code> and Figure 2 (<code>results/chart2_similarity_distribution.png</code>).</li>
  <li><code>byte_fragmentation.py</code>: Records the top-5 BPE byte-fallback cases, exporting <code>results/byte_fragmentation_summary.csv</code>.</li>
  <li><code>evaluate.py</code>: Unified 5-stage master CLI runner executing the entire benchmark suite sequentially.</li>
  <li><code>app.py</code>: Interactive 4-tab Streamlit web application featuring (1) a live Indic Token Tax &amp; cost simulator, (2) a side-by-side MiniLM vs. E5-Small semantic search comparison, (3) empirical benchmark tables, and (4) UTF-8 byte fragmentation inspection.</li>
  <li><code>generate_pdf_report.py</code>: Renders this formatted A4 technical evaluation report with embedded figures, team details, clickable links, and Appendix A.</li>
</ul>

<h2>7. Production Design Patterns &amp; Viva Defense Guide</h2>
<h3>7.1 Production Architectural Recommendations</h3>
<ul>
  <li><strong>Rule 1 (Select Multilingual Unigram Tokenizers):</strong> For regional-language interfaces or custom model fine-tuning, prioritize tokenizers with balanced multilingual or Indic-adapted vocabularies (e.g., XLM-RoBERTa, Gemma-2, or Indic-specialized tokenizers) to eliminate the 5x–9.4x BPE penalty.</li>
  <li><strong>Rule 2 (Mandate Contrastive Encoders for Indic Retrieval):</strong> Never deploy legacy distilled models such as <code>paraphrase-multilingual-MiniLM-L12-v2</code> on Bengali or Tamil vector search without re-alignment fine-tuning. Use contrastively trained encoders such as <code>multilingual-e5-small</code> (with appropriate <code>query: </code> prefixes) to preserve positive separation margins.</li>
  <li><strong>Rule 3 (English-Pivot Gateway for BPE APIs):</strong> When an organization is locked into a BPE-billed proprietary API, place a lightweight Indic-to-English translation step at the API gateway before embedding lookup and LLM synthesis, cutting token consumption by ~73%–86% on Tamil/Bengali prompts.</li>
  <li><strong>Rule 4 (Language-Normalized Rate Quotas):</strong> Public sector AI portals should normalize rate limits and token budgets across scripts so regional-language citizens do not hit throttling walls 5–7 times earlier than English users.</li>
</ul>

<h3>7.2 Comprehensive Viva Defense Q&amp;A</h3>
<ol>
  <li><strong>What is the "Indic Token Tax" and what causes it mechanically?</strong><br>
  <em>Answer:</em> It is the 5x–9.4x inflation in token count imposed on Indian scripts by Latin-centric tokenizers like OpenAI's BPE (<code>cl100k_base</code>). Because Indic characters require 3 bytes in UTF-8 and lack merged vocabulary entries in BPE, the tokenizer falls back to emitting broken single- and double-byte fragments.</li>
  <li><strong>Why did Tamil suffer a higher BPE premium (7.40x) than Hindi (5.03x) even though both use 3-byte UTF-8 characters?</strong><br>
  <em>Answer:</em> Tamil has lower representation in English-heavy BPE training data and is strongly agglutinative—attaching grammatical suffixes onto stems to form long words that never appear in BPE's merge table, driving average characters/token down to 0.73.</li>
  <li><strong>Why does SentencePiece (XLM-R) achieve near-parity across languages?</strong><br>
  <em>Answer:</em> SentencePiece uses a 250,000-token Unigram Language Model trained on temperature-balanced data across 100 languages. It retains complete Indic syllables and suffixes as single tokens (averaging 8.49–10.11 bytes/token), keeping its token premium between 1.18x and 1.28x.</li>
  <li><strong>Why does MiniLM fail on Bengali and Tamil while succeeding on Hindi?</strong><br>
  <em>Answer:</em> MiniLM's distillation corpus provides stronger cross-lingual supervision for Hindi than for Bengali and Tamil. In its vector space, Bengali and Tamil suffer from script-level anisotropy ("Hubness"): unrelated sentences in the same script cluster tightly together (0.781 cosine similarity in Tamil) while true English translations sit far away (0.292), yielding negative margins (-0.256 and -0.489).</li>
  <li><strong>How does Multilingual-E5-Small succeed even though its unrelated within-language similarity is ~0.80?</strong><br>
  <em>Answer:</em> Contrastively trained E5 embeddings inhabit a narrower geometric cone where all cosine similarities sit higher (~0.78–0.89), yet E5 maintains tight variance and a consistent positive margin (+0.065 to +0.109) between parallel pairs (0.874–0.888) and unrelated pairs, achieving 100.0% Rank-1 accuracy in Hindi and Bengali and 93.3% in Tamil.</li>
  <li><strong>Why did your notebook prepend <code>"query: "</code> to every sentence in E5-Small?</strong><br>
  <em>Answer:</em> E5 models use instruction prefixes (<code>"query: "</code> and <code>"passage: "</code>). Because our benchmark tests symmetric bitext retrieval—matching a short citizen query in an Indian language directly against its parallel short English counterpart—applying <code>"query: "</code> uniformly preserves symmetry.</li>
  <li><strong>How did you guarantee an unbiased unrelated-similarity baseline in Cell 6?</strong><br>
  <em>Answer:</em> Using <code>np.triu_indices(30, k=1)</code> on each language's 30 × 30 self-similarity matrix extracts only the 435 distinct pairs above the diagonal, excluding self-similarity (1.0 on the diagonal) and avoiding duplicate symmetric pairs.</li>
  <li><strong>Beyond API billing, how does token inflation hurt Transformer performance?</strong><br>
  <em>Answer:</em> Self-attention scales quadratically with token length (<i>O</i>(<i>L</i><sup>2</sup>)), turning a 7.4x Tamil inflation into ~54.8x more attention FLOPs. It also expands KV-cache GPU memory by 7.4x, shrinks an 8k context window from ~6,200 English words to under ~850 Tamil words, and degrades reasoning depth per token budget.</li>
</ol>

<h2>Appendix A: Complete 30-Query Parallel Corpus</h2>
<p>
Table 9 lists all 30 citizen-service intents (<code>P1</code>–<code>P30</code>) stored in <code>data/dataset.csv</code>, balanced across <em>Scheme enquiry</em>, <em>Status complaint</em>, and <em>Office lookup</em>.
</p>
<p class="caption">Table 9: Complete 30-query parallel benchmark index across all four languages (<code>data/dataset.csv</code>).</p>
<table class="compact-table">
  <thead>
    <tr>
      <th style="width: 15%;">ID &amp; Intent</th>
      <th style="width: 28%;">English (en)</th>
      <th style="width: 57%;">Indic Translations (hi / bn / ta)</th>
    </tr>
  </thead>
  <tbody>
    __APPENDIX_ROWS__
  </tbody>
</table>

<div class="callout" style="background-color: #f8fafc; border-color: #cbd5e1; border-left-color: #0f172a;">
  <div class="callout-title" style="color: #0f172a;">Project Source Code &amp; Reproduction Links</div>
  <strong>Google Colab Notebook:</strong> <a href="https://colab.research.google.com/drive/1dwSxuGSHwO1t9HedjU5-ZbxrldAT24oa?usp=sharing">https://colab.research.google.com/drive/1dwSxuGSHwO1t9HedjU5-ZbxrldAT24oa?usp=sharing</a><br>
  <strong>GitHub Repository:</strong> <a href="https://github.com/adinetech/LLM-mini_project">https://github.com/adinetech/LLM-mini_project</a>
</div>

</body>
</html>
"""


def _find_chromium_binary():
    candidates = [
        shutil.which("google-chrome"),
        shutil.which("chromium"),
        shutil.which("brave-browser"),
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    ]
    for path in candidates:
        if path and os.path.exists(path):
            return path
    return None


def _stamp_page_footers(pdf_path):
    """Stamp subtle running footer with page numbers onto pages 2+."""
    doc = fitz.open(pdf_path)
    total = len(doc)
    for i, page in enumerate(doc):
        if i == 0:
            continue
        w, h = page.rect.width, page.rect.height
        y_line = h - 32
        page.draw_line(fitz.Point(48, y_line), fitz.Point(w - 48, y_line), color=(0.82, 0.85, 0.90), width=0.6)
        page.insert_text(
            fitz.Point(48, h - 20),
            "Multilingual Tokenization & Cross-Lingual Alignment — Case Study 85",
            fontname="helv",
            fontsize=7.5,
            color=(0.45, 0.50, 0.58),
        )
        label = f"Page {i + 1} of {total}"
        tw = fitz.get_text_length(label, fontname="helv", fontsize=7.5)
        page.insert_text(
            fitz.Point(w - 48 - tw, h - 20),
            label,
            fontname="helv",
            fontsize=7.5,
            color=(0.45, 0.50, 0.58),
        )
    temp_out = pdf_path + ".stamped.pdf"
    doc.save(temp_out, garbage=4, deflate=True)
    doc.close()
    os.replace(temp_out, pdf_path)


def generate_pdf(output_filename="Project_Report.pdf", adine_only=False):
    appendix_rows = build_appendix_rows("data/dataset.csv")
    team_title = "Submitted By" if adine_only else "Project Team Members"
    team_rows = TEAM_ROWS_ADINE if adine_only else TEAM_ROWS_FULL
    rendered_html = (
        HTML_TEMPLATE.replace("__APPENDIX_ROWS__", appendix_rows)
        .replace("__TEAM_TITLE__", team_title)
        .replace("__TEAM_ROWS__", team_rows)
    )

    browser = _find_chromium_binary()
    if browser:
        with tempfile.TemporaryDirectory() as tmpdir:
            html_path = os.path.join(tmpdir, "report.html")
            # Rewrite relative asset paths to absolute file:// paths for headless browser
            abs_html = rendered_html.replace(
                'src="results/', f'src="file://{os.path.abspath("results")}/'
            )
            with open(html_path, "w", encoding="utf-8") as f:
                f.write(abs_html)
            cmd = [
                browser,
                "--headless",
                "--disable-gpu",
                "--no-pdf-header-footer",
                f"--print-to-pdf={os.path.abspath(output_filename)}",
                f"file://{html_path}",
            ]
            subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        _stamp_page_footers(output_filename)
        doc = fitz.open(output_filename)
        page_count = len(doc)
        doc.close()
        print(f"Generated {output_filename} via Chromium ({page_count} A4 pages with clickable links & footers).")
        return

    # Fallback: PyMuPDF Story renderer if no Chromium browser is installed
    arch = fitz.Archive(".")
    story = fitz.Story(html=rendered_html, archive=arch)
    temp_pdf = "/tmp/temp_report.pdf"
    writer = fitz.DocumentWriter(temp_pdf)
    rect = fitz.paper_rect("a4")
    where = rect + (48, 46, -48, -46)

    page_count = 0
    more = 1
    while more:
        page_count += 1
        dev = writer.begin_page(rect)
        more, _ = story.place(where)
        story.draw(dev)
        writer.end_page()
    writer.close()

    colab_url = "https://colab.research.google.com/drive/1dwSxuGSHwO1t9HedjU5-ZbxrldAT24oa?usp=sharing"
    doc = fitz.open(temp_pdf)
    for page in doc:
        for r in page.search_for("colab.research.google.com"):
            clickable_rect = fitz.Rect(r.x0 - 2, r.y0 - 2, r.x1 + 120, r.y1 + 2)
            page.insert_link({"kind": fitz.LINK_URI, "from": clickable_rect, "uri": colab_url})
    doc.save(output_filename)
    doc.close()
    _stamp_page_footers(output_filename)
    print(f"Generated {output_filename} via PyMuPDF fallback ({page_count} A4 pages).")


if __name__ == "__main__":
    generate_pdf("Project_Report.pdf", adine_only=False)
    generate_pdf("Adine_Project_Report.pdf", adine_only=True)
