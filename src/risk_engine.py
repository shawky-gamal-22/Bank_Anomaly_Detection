from scipy import stats 
import numpy as np

class RiskEngine:
    def __init__(self):
        self.df = None

    def assign_data(self, df):
        self.df = df.copy()

    def score_customers(self, features):

        features["z_score_amount"] = stats.zscore(features["total_amount"])
        features["z_score_velocity"] = stats.zscore(features["daily_velocity"])

        features["risk_score"] = (0.7* np.abs(features["z_score_amount"]) + 0.3* np.abs(features["z_score_velocity"]))

        features = self.flag_high_risk_customers(features)

        return features    
    
    def flag_high_risk_customers(self, features, threshold=3.0):
        if features is None:
            raise ValueError("Data not assigned. Please assign data before flagging high-risk customers.")

        conditions = [
            (np.abs(features["risk_score"]) <= 1.0),
            (np.abs(features["risk_score"]) > 1.0) & (np.abs(features["risk_score"]) <= 2.0),
            (np.abs(features["risk_score"]) > 2.0) & (np.abs(features["risk_score"]) <= 3.0),
            (np.abs(features["risk_score"]) > 3.0)
        ]

        choices = ["Low", "Medium", "High", "Critical"]

        features["velocity_band"] = np.select(conditions, choices, default="Unknown")

        
        return features

    def flag_suspicious_transactions(self, dataFrame):
        # Placeholder for flagging suspicious transactions logic
        
        if dataFrame is None:
            raise ValueError("Data not assigned. Please assign data before flagging suspicious transactions.")
        
        filter = (dataFrame["isFraud"] ==1 ) | (dataFrame["isFlaggedFraud"] ==1)
        flagged_transactions = dataFrame[filter]
        return flagged_transactions