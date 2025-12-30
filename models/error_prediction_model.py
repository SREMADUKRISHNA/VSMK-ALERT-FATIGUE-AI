from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
import pickle
import os

class ErrorPredictionModel:
    """
    Predicts the probability that the NEXT decision will be an error.
    """
    def __init__(self):
        self.model = Pipeline([
            ('scaler', StandardScaler()),
            ('clf', LogisticRegression())
        ])
        self.is_trained = False
        self.path = "models/error_pred_lr.pkl"

    def train(self, X, y):
        self.model.fit(X, y)
        self.is_trained = True
        
    def predict_proba(self, X):
        if not self.is_trained:
            return 0.0
        return self.model.predict_proba(X)[0][1]
