# FILE 2: feature_engineer.py

import numpy as np

AMINO_ACIDS = list("ACDEFGHIKLMNPQRSTVWY")

def amino_acid_vector(seq):
    """
    Converts protein sequence into numerical vector.
    """
    length = len(seq)
    vec = []

    for aa in AMINO_ACIDS:
        vec.append(seq.count(aa) / length)

    return np.array(vec)


def build_features(dataset):
    X = []
    y = []

    for item in dataset:
        X.append(amino_acid_vector(item["sequence"]))
        y.append(item["label"])

    return np.array(X), np.array(y)