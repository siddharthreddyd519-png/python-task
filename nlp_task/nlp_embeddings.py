"""
NLP task: turn SMS-like messages into sentence embeddings.

Input files:
  - spam_ham_dataset.csv: message text plus ham/spam label
  - messages.txt: same messages, one per line (for raw-text inspection)

Install:
  pip install pandas numpy sentence-transformers

Run:
  python nlp_embeddings.py

Note:
  This is a small, synthetic practice dataset. It is useful for learning the
  workflow, but it is not suitable for evaluating a real spam filter.
"""

import re
import numpy as np
import pandas as pd
from sentence_transformers import SentenceTransformer


def clean_text(text: str) -> str:
    """Basic cleaning: lowercase, remove HTML-like tags, normalize whitespace."""
    text = str(text).lower()
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"\\s+", " ", text)
    return text.strip()


def main():
    # 1. Load structured data
    df = pd.read_csv("spam_ham_dataset.csv")

    # 2. Explore the dataset
    print("First five rows:")
    print(df.head())
    print("\\nDataset shape:", df.shape)
    print("\\nLabel counts:")
    print(df["label"].value_counts())
    print("\\nMissing values:")
    print(df.isna().sum())

    # 3. Clean the message text
    df["clean_text"] = df["text"].fillna("").apply(clean_text)

    # 4. Convert each message into a 384-dimensional sentence embedding
    model = SentenceTransformer("all-MiniLM-L6-v2")
    embeddings = model.encode(
        df["clean_text"].tolist(),
        show_progress_bar=True,
        convert_to_numpy=True
    )

    # 5. Save the vectors and a copy of the processed table
    np.save("message_embeddings.npy", embeddings)
    df.to_csv("processed_messages.csv", index=False)

    print("\\nEmbedding matrix shape:", embeddings.shape)
    print("Saved: message_embeddings.npy")
    print("Saved: processed_messages.csv")
    print("Each row in the embedding matrix represents one message.")


if __name__ == "__main__":
    main()
