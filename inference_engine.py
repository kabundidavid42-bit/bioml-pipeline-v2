# FILE 4: inference_engine.py

from data_loader import hash_sequence
from feature_engineer import amino_acid_vector
import numpy as np

class InferenceEngine:

    def __init__(self, model):
        self.model = model
        self.cache = set()

    def is_duplicate(self, seq):
        return hash_sequence(seq) in self.cache

    def predict_sequence(self, seq):

        if self.is_duplicate(seq):
            return {
                "status": "rejected",
                "reason": "duplicate sequence detected"
            }

        self.cache.add(hash_sequence(seq))

        features = amino_acid_vector(seq).reshape(1, -1)
        prediction = self.model.predict(features)[0]

        return {
            "status": "success",
            "prediction": prediction
        }