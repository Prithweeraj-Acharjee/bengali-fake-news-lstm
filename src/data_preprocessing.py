"""
Bengali Fake News Detection - Data Preprocessing Module

Handles text cleaning, tokenization, and feature extraction
for Bengali language news articles.
"""

import re
import numpy as np


def clean_bengali_text(text: str) -> str:
    """Remove special characters and normalize Bengali text."""
    text = re.sub(r'[^\u0980-\u09FF\s]', '', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text


def tokenize(text: str, max_length: int = 512) -> list:
    """Tokenize Bengali text into word-level tokens."""
    tokens = text.split()
    if len(tokens) > max_length:
        tokens = tokens[:max_length]
    return tokens


def build_vocabulary(corpus: list, min_freq: int = 2) -> dict:
    """Build vocabulary from corpus with minimum frequency threshold."""
    word_freq = {}
    for text in corpus:
        for word in text.split():
            word_freq[word] = word_freq.get(word, 0) + 1

    vocab = {'<PAD>': 0, '<UNK>': 1}
    idx = 2
    for word, freq in sorted(word_freq.items(), key=lambda x: -x[1]):
        if freq >= min_freq:
            vocab[word] = idx
            idx += 1
    return vocab


def encode_text(text: str, vocab: dict, max_length: int = 512) -> np.ndarray:
    """Encode text to integer sequence using vocabulary."""
    tokens = tokenize(text, max_length)
    encoded = [vocab.get(t, vocab['<UNK>']) for t in tokens]
    padded = encoded + [vocab['<PAD>']] * (max_length - len(encoded))
    return np.array(padded[:max_length])
