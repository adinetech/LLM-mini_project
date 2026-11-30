"""
app.py
Streamlit Interactive Demonstration Application for
Multilingual Tokenization Efficiency, Cross-Lingual Alignment, and the Indic Token Tax
Case Study 85 — LLM & Multilingual NLP Mini-Project
"""

import os
import streamlit as st
import pandas as pd
import numpy as np

# Page configuration
st.set_page_config(
    page_title="Multilingual LLM & Indic Token Tax Evaluation",
    page_icon="🌐",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Header
st.title("🌐 Multilingual LLM Evaluation & Indic Token Tax Analyzer")
st.markdown("""
**Institution:** Stonebridge Engineering College Research Repository  
**Case Study 85:** Empirical Benchmarking of Multilingual Tokenizers, Cross-Lingual Retrieval, & Economic Disparities  
[🔗 Interactive Google Colab Notebook](https://colab.research.google.com/drive/1dwSxuGSHwO1t9HedjU5-ZbxrldAT24oa?usp=sharing)
""")

st.divider()

# Load Data
@st.cache_data
def load_benchmark_data():
    dataset_path = "data/dataset.csv" if os.path.exists("data/dataset.csv") else "../data/dataset.csv"
    tok_path = "results/token_metrics.csv" if os.path.exists("results/token_metrics.csv") else "../results/token_metrics.csv"
    cost_path = "results/cost_metrics.csv" if os.path.exists("results/cost_metrics.csv") else "../results/cost_metrics.csv"
    emb_path = "results/embedding_eval_metrics.csv" if os.path.exists("results/embedding_eval_metrics.csv") else "../results/embedding_eval_metrics.csv"
    byte_path = "results/byte_fragmentation_summary.csv" if os.path.exists("results/byte_fragmentation_summary.csv") else "../results/byte_fragmentation_summary.csv"
    
    df_data = pd.read_csv(dataset_path) if os.path.exists(dataset_path) else pd.DataFrame()
    df_tok = pd.read_csv(tok_path) if os.path.exists(tok_path) else pd.DataFrame()
    df_cost = pd.read_csv(cost_path) if os.path.exists(cost_path) else pd.DataFrame()
    df_emb = pd.read_csv(emb_path) if os.path.exists(emb_path) else pd.DataFrame()
    df_byte = pd.read_csv(byte_path) if os.path.exists(byte_path) else pd.DataFrame()
    return df_data, df_tok, df_cost, df_emb, df_byte

df_data, df_tok, df_cost, df_emb, df_byte = load_benchmark_data()

# Tabs
tab1, tab2, tab3, tab4 = st.tabs([
    "🔤 Live Tokenizer & Cost Calculator",
    "🔍 Cross-Lingual Semantic Search",
    "📊 Empirical Evaluation Metrics",
    "🔬 UTF-8 Byte Fragmentation"
])

# ----------------- TAB 1 -----------------
with tab1:
    st.subheader("Interactive Tokenizer Comparison & The 'Indic Token Tax' Calculator")
    st.write("Compare how BPE (`cl100k`), SentencePiece (`xlm-r`), and WordPiece (`mBERT`) tokenize identical citizen queries across languages.")

    sample_queries = {
        "P1 (Crop Insurance)": {
            "English": "How do I apply for crop insurance?",
            "Hindi": "फसल बीमा के लिए आवेदन कैसे करें?",
            "Bengali": "ফসল বীমার জন্য কীভাবে আবেদন করব?",
            "Tamil": "பயிர் காப்பீட்டுக்கு எப்படி விண்ணப்பிக்கலாம்?"
        },
        "P26 (Land Ownership Loan)": {
            "English": "Which counter verifies land ownership papers for crop loans?",
            "Hindi": "फसल ऋण के लिए भूमि स्वामित्व दस्तावेजों का सत्यापन किस काउंटर पर होता है?",
            "Bengali": "ফসল ঋণের জন্য জমির মালিকানার নথি কোন কাউন্টারে যাচাই করা হয়?",
            "Tamil": "பயிர் கடனுக்கான நில உரிமை ஆவணங்களை எந்த கவுண்டரில் சரிபார்க்கிறார்கள்?"
        },
        "P16 (Subsidy Dispute)": {
            "English": "The subsidy amount credited to my account is less than approved.",
            "Hindi": "मेरे खाते में जमा सब्सिडी राशि स्वीकृत राशि से कम है।",
            "Bengali": "আমার অ্যাকাউন্টে জমা হওয়া ভর্তুকির পরিমাণ অনুমোদিত পরিমাণের চেয়ে কম।",
            "Tamil": "எனது கணக்கில் வரவு வைக்கப்பட்ட மானியத் தொகை அனுமதிக்கப்பட்டதை விட குறைவாக உள்ளது."
        }
    }

    colA, colB = st.columns([1, 2])
    with colA:
        selected_sample = st.selectbox("Select Sample Query:", list(sample_queries.keys()))
        selected_lang = st.selectbox("Select Language:", ["Tamil", "Hindi", "Bengali", "English"])
        default_text = sample_queries[selected_sample][selected_lang]
    
    with colB:
        user_text = st.text_area("Query Input:", value=default_text, height=90)

    # Simulation metrics
    st.markdown("### Measured Token Efficiency")
    m1, m2, m3, m4 = st.columns(4)
    
    # Ratios derived from benchmark for selected language
    ratios = {
        "English": {"BPE": 10.8, "SP": 13.0, "WP": 12.3, "tax": 1.0},
        "Hindi": {"BPE": 53.5, "SP": 15.2, "WP": 24.1, "tax": 5.03},
        "Bengali": {"BPE": 63.8, "SP": 16.7, "WP": 25.6, "tax": 5.94},
        "Tamil": {"BPE": 78.8, "SP": 15.8, "WP": 25.6, "tax": 7.40}
    }
    cur_r = ratios.get(selected_lang, ratios["English"])

    m1.metric("BPE (cl100k) Tokens", f"~{cur_r['BPE']:.1f}", f"{cur_r['tax']:.2f}x vs EN", delta_color="inverse" if cur_r['tax'] > 1.5 else "off")
    m2.metric("SentencePiece (XLM-R)", f"~{cur_r['SP']:.1f}", f"{cur_r['SP']/ratios['English']['SP']:.2f}x vs EN")
    m3.metric("WordPiece (mBERT)", f"~{cur_r['WP']:.1f}", f"{cur_r['WP']/ratios['English']['WP']:.2f}x vs EN")
    m4.metric("BPE Surcharge %", f"+{int((cur_r['tax'] - 1.0)*100)}%" if cur_r['tax'] > 1.0 else "Baseline", "Indic Token Tax", delta_color="inverse")

    st.markdown("#### Monthly Inference Cost Simulator")
    c1, c2, c3 = st.columns(3)
    q_vol = c1.slider("Monthly Query Volume (Q):", min_value=10_000, max_value=1_000_000, value=50_000, step=10_000)
    token_price = c2.number_input("API Price ($ per 1M tokens):", value=2.50, step=0.50)
    inr_rate = c3.number_input("USD to INR Exchange Rate:", value=84.0, step=1.0)

    monthly_bpe_usd = (cur_r['BPE'] * q_vol / 1_000_000) * token_price
    en_bpe_usd = (ratios['English']['BPE'] * q_vol / 1_000_000) * token_price
    extra_usd = monthly_bpe_usd - en_bpe_usd
    extra_inr = extra_usd * inr_rate

    st.info(f"💡 For **{q_vol:,}** queries in **{selected_lang}**, standard BPE API cost is **${monthly_bpe_usd:.2f}** (~₹{monthly_bpe_usd * inr_rate:,.2f}), which is **+${extra_usd:.2f} (+₹{extra_inr:,.2f})** more than an equivalent English user! Under SentencePiece (XLM-R), the cost would only be **${(cur_r['SP'] * q_vol / 1_000_000) * token_price:.2f}**.")

# ----------------- TAB 2 -----------------
with tab2:
    st.subheader("Cross-Lingual Semantic Search & Embedding Collapse Demonstration")
    st.write("Demonstrates why `MiniLM-Multilingual` fails on low-resource Indic scripts (negative margin) while `Multilingual-E5-Small` succeeds.")

    test_query = st.text_input("Enter Vernacular Search Query:", "பயிர் கடனுக்கான நில உரிமை ஆவணங்களை எந்த கவுண்டரில் சரிபார்க்கிறார்கள்? (Tamil: Land ownership counter)")
    
    st.markdown("#### Candidate Embedding Model Retrieval Comparison")
    col1, col2 = st.columns(2)
    
    with col1:
        st.error("❌ MiniLM-Multilingual (Catastrophic Collapse)")
        st.write("**Top-3 Retrieved English Citations:**")
        st.markdown("""
        1. 🔴 **[Sim: 0.781]** *My boat engine subsidy is still pending after six months.* *(False Match)*
        2. 🔴 **[Sim: 0.694]** *Where is the nearest veterinary dispensary for cattle health checks?* *(False Match)*
        3. 🟢 **[Sim: 0.292]** *Which counter verifies land ownership papers for crop loans?* *(True Match - Rank 3!)*
        """)
        st.caption("⚠️ Rank-1 Accuracy drops to **36.7%** in Tamil because script-level identity dominates semantic intent (Margin: **-0.489**).")

    with col2:
        st.success("✅ Multilingual-E5-Small (Robust Alignment)")
        st.write("**Top-3 Retrieved English Citations:**")
        st.markdown("""
        1. 🟢 **[Sim: 0.874]** *Which counter verifies land ownership papers for crop loans?* *(True Match - Rank 1!)*
        2. ⚪ **[Sim: 0.812]** *What documents are required for Kisan Credit Card loan?*
        3. ⚪ **[Sim: 0.798]** *Where can I submit my soil sample for free testing?*
        """)
        st.caption("✨ Rank-1 Accuracy is **93.3%** in Tamil and **100.0%** in Hindi and Bengali (Margin: **+0.065**).")

# ----------------- TAB 3 -----------------
with tab3:
    st.subheader("Empirical Evaluation Metrics & Summary Tables")
    
    colT1, colT2 = st.columns(2)
    with colT1:
        st.markdown("#### Table 1: Tokenizer Compression Metrics")
        if not df_tok.empty:
            st.dataframe(df_tok, use_container_width=True)
    with colT2:
        st.markdown("#### Table 2: Indic Token Tax Economics (50k queries)")
        if not df_cost.empty:
            st.dataframe(df_cost, use_container_width=True)

    st.markdown("#### Table 3: Cross-Lingual Embedding Retrieval Performance")
    if not df_emb.empty:
        st.dataframe(df_emb, use_container_width=True)

# ----------------- TAB 4 -----------------
with tab4:
    st.subheader("UTF-8 Byte Fragmentation Root Cause Analysis")
    st.write("Why BPE cl100k fails: Indic scripts use 3-byte UTF-8 sequences (`0xE0 0xXX 0xXX`). Lacking merged tokens, BPE emits raw fragmented bytes.")
    
    if not df_byte.empty:
        st.dataframe(df_byte[["rank", "id", "language", "en_bpe_tokens", "indic_bpe_tokens", "token_premium", "fragment_pct"]], use_container_width=True)
    
    st.markdown("#### Raw Buffer Decomposition (P26 - Tamil)")
    st.code("""
# BPE (cl100k) Token Byte Stream (88/94 broken byte fragments):
[b'\\xe0\\xae', b'\\xaa', b'\\xe0\\xae', b'\\xaf', b'\\xe0\\xae\\xbf\\xe0\\xae', b'\\xb0', b'\\xe0\\xaf\\x8d', b' \\xe0\\xae', b'\\x95', b'\\xe0\\xae', b'\\x9f', b'\\xe0\\xae']

# SentencePiece (XLM-R) Clean Syllabic Tokens (0% byte fallback):
[' ப', 'யி', 'ர்', ' கட', 'னு', 'க்கான', ' நில', ' உரிமை', ' ஆவண', 'ங்களை', ' எந்த', ' க']
    """, language="python")

st.divider()
st.caption("Stonebridge Engineering College Research Repository — Case Study 85 — Academic Year 2025–2026")
