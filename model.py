# FILE 3: model.py

from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder

class ProteinModel:

    def __init__(self):
        self.model = RandomForestClassifier(
            n_estimators=200,
            random_state=42
        )
        self.encoder = LabelEncoder()

    def train(self, X, y):
        y_encoded = self.encoder.fit_transform(y)
        self.model.fit(X, y_encoded)

    def predict(self, X):
        preds = self.model.predict(X)
        return self.encoder.inverse_transform(preds)

    def evaluate(self, X, y):
        from sklearn.metrics import classification_report

        y_encoded = self.encoder.transform(y)
        preds = self.model.predict(X)

        return classification_report(
            y_encoded,
            preds,
            target_names=self.encoder.classes_
        )