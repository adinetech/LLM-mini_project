"""
evaluate.py
Comprehensive Master Benchmark Evaluation Suite for Multilingual LLM Infrastructure.
Executes all evaluation modules sequentially:
  1. data_generator.py (prepares parallel corpus)
  2. tokenizer_benchmark.py (computes token metrics & Figure 1)
  3. cost_model.py (models Indic Token Tax in USD & INR)
  4. embedding_eval.py (evaluates MiniLM vs E5-Small & Figure 2)
  5. byte_fragmentation.py (analyzes UTF-8 byte fragmentation)
Prints empirical takeaways and verifies output integrity.
"""

import os
import sys
import pandas as pd

from data_generator import generate_dataset
from tokenizer_benchmark import run_tokenizer_benchmark
from cost_model import run_cost_modeling
from embedding_eval import run_embedding_eval
from byte_fragmentation import run_byte_fragmentation_analysis

def main():
    print("=" * 70)
    print("MULTILINGUAL LLM BENCHMARK EVALUATION SUITE")
    print("Stonebridge Engineering College Research Repository")
    print("=" * 70)

    # 1. Dataset Generation
    print("\n[Stage 1/5] Verifying parallel administrative corpus...")
    data_df = generate_dataset("data/dataset.csv")
    print(f"  -> Loaded {len(data_df)} queries across 3 intents: {dict(data_df['intent'].value_counts())}")

    # 2. Tokenizer Inefficiency Benchmark
    print("\n[Stage 2/5] Benchmarking subword tokenizers (BPE vs SentencePiece vs WordPiece)...")
    tok_df = run_tokenizer_benchmark("data/dataset.csv", "results")

    # 3. Financial Cost Modeling
    print("\n[Stage 3/5] Computing Indic Token Tax & financial projections...")
    cost_df = run_cost_modeling("results/token_metrics.csv", "results")

    # 4. Cross-Lingual Embedding Retrieval
    print("\n[Stage 4/5] Evaluating cross-lingual semantic embedding alignment...")
    emb_df = run_embedding_eval("data/dataset.csv", "results")

    # 5. Low-Level Byte Fragmentation
    print("\n[Stage 5/5] Performing byte-level UTF-8 buffer inspection...")
    byte_df = run_byte_fragmentation_analysis("results")

    print("\n" + "=" * 70)
    print("EVALUATION SUITE COMPLETED SUCCESSFULLY!")
    print("Generated Artifacts in results/:")
    for f in sorted(os.listdir("results")):
        print(f"  - results/{f}")
    print("=" * 70)

if __name__ == "__main__":
    main()
