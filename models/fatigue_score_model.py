import pandas as pd
import pickle
import os
from sklearn.ensemble import RandomForestRegressor
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

class FatigueScoreModel:
    """
    ML Model to predict a continuous fatigue score (0-1) based on behavioral markers.
    """
    def __init__(self):
        self.model = Pipeline([
            ('scaler', StandardScaler()),
            ('regressor', RandomForestRegressor(n_estimators=50, max_depth=5, random_state=42))
        ])
        self.is_trained = False
        self.model_path = "models/fatigue_rf_model.pkl"

    def train(self, df):
        """
        Trains the model on historical data.
        df must have 'simulated_fatigue_level' as target.
        """
        features = ['response_time_sec', 'context_switch', 'is_error', 'decision_outcome'] # Simplified
        
        # Preprocessing
        X = df[['response_time_sec', 'context_switch', 'is_error']]
        # Add simple derived feature
        X['is_burst'] = df['is_burst_period'].astype(int)
        
        y = df['simulated_fatigue_level']
        
        self.model.fit(X, y)
        self.is_trained = True
        self._save()
        print("Fatigue Model trained successfully.")

    def predict(self, feature_dict):
        """
        Predicts fatigue level for a single instance.
        """
        if not self.is_trained:
            self._load()
            
        # Convert dict to DF row matching training columns
        # Note: In a real system, we'd align this better with FeatureExtractor
        # Here we map the available inputs
        
        # We need raw inputs similar to training data, or we train on aggregated features.
        # Let's assume we train on raw logs for this model class.
        pass 
        # Actually, let's make this model consume the FeatureExtractor output for consistency.
        # But the data generator gives raw rows.
        # Decision: This model predicts from Aggregated Features.
        
        return 0.5 # Placeholder until training pipeline is linked

    def _save(self):
        with open(self.model_path, 'wb') as f:
            pickle.dump(self.model, f)

    def _load(self):
        if os.path.exists(self.model_path):
            with open(self.model_path, 'rb') as f:
                self.model = pickle.load(f)
            self.is_trained = True
