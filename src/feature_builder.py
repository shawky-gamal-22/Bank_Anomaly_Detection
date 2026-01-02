

class FeatureBuilder:
    
    def __init__(self):
        self.features = None

    def assign_df(self, df):
        self.df = df.copy()

    def build_features(self):

        if "timestamp" not in self.df.columns:
            return None

        customer_stats = self.df.groupby("nameOrig").agg({
            'amount':["count","sum","mean","max"]
        })

        customer_stats.columns = [
            'num_transactions',
            'total_amount',
            'avg_amount',
            'max_amount'
        ]

        self.df["day"] = self.df["step"] // 24
        daily_counts = self.df.groupby(['nameOrig', 'day']).size().reset_index(name='daily_count')
        velocity = daily_counts.groupby('nameOrig')['daily_count'].mean()
        
        customer_stats["daily_velocity"] = velocity


        self.df["rolling_tmp"] = self.df.groupby('nameOrig')['amount'].transform(
            lambda x: x.rolling(window=3, min_periods=1).mean()
        )
        customer_stats["latest_rolling_mean"] = self.df.groupby('nameOrig')["rolling_tmp"].last()

        self.features = customer_stats

        return self.features.sort_values(by="num_transactions", ascending=False)