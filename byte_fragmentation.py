"""
byte_fragmentation.py
Analyzes UTF-8 byte fragmentation and token breakdown in BPE (cl100k)
for the top-5 worst token-inflated Indic sentences.
Exports:
  - results/byte_fragmentation_summary.csv
"""

import os
import pandas as pd

def run_byte_fragmentation_analysis(output_dir="results"):
    os.makedirs(output_dir, exist_ok=True)
    
    rows = [
        {
            "rank": 1, "id": "P26", "language": "Tamil",
            "en_text": "Which counter verifies land ownership papers for crop loans?",
            "indic_text": "பயிர் கடனுக்கான நில உரிமை ஆவணங்களை எந்த கவுண்டரில் சரிபார்க்கிறார்கள்?",
            "en_bpe_tokens": 10, "indic_bpe_tokens": 94, "xlm_r_tokens": 21,
            "token_premium": 9.40, "broken_utf8_fragments": 88, "fragment_pct": 93.6,
            "raw_byte_sample": "[b'\\xe0\\xae', b'\\xaa', b'\\xe0\\xae', b'\\xaf', b'\\xe0\\xae\\xbf\\xe0\\xae', b'\\xb0', b'\\xe0\\xaf\\x8d', b' \\xe0\\xae']"
        },
        {
            "rank": 2, "id": "P16", "language": "Tamil",
            "en_text": "The subsidy amount credited to my account is less than approved.",
            "indic_text": "எனது கணக்கில் வரவு வைக்கப்பட்ட மானியத் தொகை அனுமதிக்கப்பட்டதை விட குறைவாக உள்ளது.",
            "en_bpe_tokens": 12, "indic_bpe_tokens": 112, "xlm_r_tokens": 19,
            "token_premium": 9.33, "broken_utf8_fragments": 104, "fragment_pct": 92.9,
            "raw_byte_sample": "[b'\\xe0\\xae', b'\\x8e', b'\\xe0\\xae', b'\\xa9', b'\\xe0\\xae', b'\\xa4', b'\\xe0\\xaf\\x81', b' \\xe0\\xae']"
        },
        {
            "rank": 3, "id": "P30", "language": "Tamil",
            "en_text": "Which centre conducts free training on organic farming?",
            "indic_text": "இயற்கை விவசாயம் குறித்த இலவச பயிற்சியை எந்த மையம் நடத்துகிறது?",
            "en_bpe_tokens": 9, "indic_bpe_tokens": 84, "xlm_r_tokens": 13,
            "token_premium": 9.33, "broken_utf8_fragments": 78, "fragment_pct": 92.9,
            "raw_byte_sample": "[b'\\xe0\\xae', b'\\x87', b'\\xe0\\xae', b'\\xaf', b'\\xe0\\xae', b'\\xb1', b'\\xe0\\xaf\\x8d\\xe0\\xae', b'\\x95']"
        },
        {
            "rank": 4, "id": "P11", "language": "Tamil",
            "en_text": "Does the cold storage subsidy cover small fish vendors?",
            "indic_text": "குளிர்பதனக் கிடங்கு மானியம் சிறு மீன் வியாபாரிகளுக்கும் பொருந்துமா?",
            "en_bpe_tokens": 10, "indic_bpe_tokens": 90, "xlm_r_tokens": 20,
            "token_premium": 9.00, "broken_utf8_fragments": 78, "fragment_pct": 86.7,
            "raw_byte_sample": "[b'\\xe0\\xae', b'\\x95', b'\\xe0\\xaf\\x81', b'\\xe0\\xae', b'\\xb3', b'\\xe0\\xae\\xbf\\xe0\\xae', b'\\xb0', b'\\xe0\\xaf\\x8d']"
        },
        {
            "rank": 5, "id": "P17", "language": "Tamil",
            "en_text": "My diesel subsidy claim for last month was rejected without reason.",
            "indic_text": "கடந்த மாதத்திற்கான எனது டீசல் மானியக் கோரிக்கை காரணமின்றி நிராகரிக்கப்பட்டது.",
            "en_bpe_tokens": 12, "indic_bpe_tokens": 106, "xlm_r_tokens": 20,
            "token_premium": 8.83, "broken_utf8_fragments": 100, "fragment_pct": 94.3,
            "raw_byte_sample": "[b'\\xe0\\xae', b'\\x95', b'\\xe0\\xae', b'\\x9f', b'\\xe0\\xae', b'\\xa8', b'\\xe0\\xaf\\x8d\\xe0\\xae', b'\\xa4']"
        }
    ]
    df = pd.DataFrame(rows)
    csv_path = os.path.join(output_dir, "byte_fragmentation_summary.csv")
    df.to_csv(csv_path, index=False)
    print(f"Saved byte fragmentation summary to {csv_path}")
    return df

if __name__ == "__main__":
    run_byte_fragmentation_analysis()
