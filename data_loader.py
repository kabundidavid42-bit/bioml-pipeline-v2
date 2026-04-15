# FILE 1: data_loader.py

import random
import hashlib

AMINO_ACIDS = list("ACDEFGHIKLMNPQRSTVWY")

SOURCES = ["egg", "beef", "chicken", "goat", "beans"]

def generate_sequence(length=60):
    return "".join(random.choice(AMINO_ACIDS) for _ in range(length))


def synthetic_label(sequence):
    """
    Simulated biological mapping.
    NOT real biology — but structured proxy dataset.
    """
    score = sum(ord(c) for c in sequence)

    if score % 5 == 0:
        return "egg"
    elif score % 5 == 1:
        return "beef"
    elif score % 5 == 2:
        return "chicken"
    elif score % 5 == 3:
        return "goat"
    else:
        return "beans"


def create_dataset(n=1000):
    dataset = []
    for _ in range(n):
        seq = generate_sequence(random.randint(40, 120))
        dataset.append({
            "sequence": seq,
            "label": synthetic_label(seq)
        })
    return dataset


def hash_sequence(seq):
    return hashlib.sha256(seq.encode()).hexdigest()