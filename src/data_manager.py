import pandas as pd

class DataManager:
    
    def __init__(self):
        pass

    def check_path(self, path: str) -> bool:
        try:
            with open(path, 'r'):
                return True
        except FileNotFoundError:
            print("File not found. Please check the path and try again.")
            return False
    
    def load_dataset(self):
        path = input("Enter the path to the dataset CSV file: ")
        print("📂 Loading dataset...")
        try:
            if not self.check_path(path):
                return None
            data = pd.read_csv(path)

            df_new = data[(data["isFraud"] == 1) | (data["isFlaggedFraud"] == 1) | 
            ((data["amount"] != 0) & (data["oldbalanceOrg"] - data["newbalanceOrig"] == data["amount"]) & 
            ((data["newbalanceDest"] - data["oldbalanceDest"] == data["amount"]) | (data["nameDest"].str.contains("M")))) |
            ((data["amount"] != 0) & (data["newbalanceOrig"] - data["oldbalanceOrg"] == data["amount"]) & ((data["oldbalanceDest"] - data["newbalanceDest"] == data["amount"])))]

            print("Dataset loaded successfully.")
            return df_new
        except Exception as e:
            print(f"Error loading dataset: {e}")
            return None
