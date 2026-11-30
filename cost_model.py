"""
cost_model.py
Calculates monthly inference economics and the "Indic Token Tax" across languages.
Formula:
  C_monthly = ((N_tok * Q) / 1,000,000) * P_1M
Baseline assumptions:
  - Q = 50,000 queries / month
  - P_1M = $2.50 per 1M blended input tokens
  - USD to INR = 84.00
Exports:
  - results/cost_metrics.csv
"""

import os
import pandas as pd

def run_cost_modeling(token_metrics_path="results/token_metrics.csv", output_dir="results",
                     queries_per_month=50_000, price_per_1m_usd=2.50, usd_to_inr=84.0):
    os.makedirs(output_dir, exist_ok=True)
    
    if os.path.exists(token_metrics_path):
        tok_df = pd.read_csv(token_metrics_path)
    else:
        # Fallback values from benchmark
        raw_data = [
            ("BPE (cl100k)", "English", 10.77),
            ("BPE (cl100k)", "Hindi", 53.53),
            ("BPE (cl100k)", "Bengali", 63.77),
            ("BPE (cl100k)", "Tamil", 78.80),
            ("SentencePiece (XLM-R)", "English", 13.00),
            ("SentencePiece (XLM-R)", "Hindi", 15.23),
            ("SentencePiece (XLM-R)", "Bengali", 16.70),
            ("SentencePiece (XLM-R)", "Tamil", 15.80),
            ("WordPiece (mBERT)", "English", 12.27),
            ("WordPiece (mBERT)", "Hindi", 24.10),
            ("WordPiece (mBERT)", "Bengali", 25.60),
            ("WordPiece (mBERT)", "Tamil", 25.60),
        ]
        tok_df = pd.DataFrame(raw_data, columns=["tokenizer", "language", "avg_tokens"])

    cost_df = tok_df[["tokenizer", "language", "avg_tokens"]].copy()
    cost_df["monthly_tokens"] = (cost_df["avg_tokens"] * queries_per_month).round(0).astype(int)
    cost_df["monthly_cost_usd"] = ((cost_df["monthly_tokens"] / 1_000_000) * price_per_1m_usd).round(2)
    
    # Calculate extra cost relative to English for each tokenizer
    en_costs = cost_df[cost_df["language"] == "English"].set_index("tokenizer")["monthly_cost_usd"]
    cost_df["extra_vs_english_usd"] = cost_df.apply(
        lambda r: round(r["monthly_cost_usd"] - en_costs[r["tokenizer"]], 2), axis=1
    )
    cost_df["extra_vs_english_inr"] = (cost_df["extra_vs_english_usd"] * usd_to_inr).round(2)
    
    # Calculate surcharge percentage
    cost_df["surcharge_pct"] = cost_df.apply(
        lambda r: f"+{int(round(100 * (r['monthly_cost_usd'] - en_costs[r['tokenizer']]) / en_costs[r['tokenizer']]))}%"
        if r["language"] != "English" else "Baseline", axis=1
    )

    out_csv = os.path.join(output_dir, "cost_metrics.csv")
    cost_df.to_csv(out_csv, index=False)
    print(f"Saved financial cost modeling to {out_csv}")
    return cost_df

if __name__ == "__main__":
    run_cost_modeling()
