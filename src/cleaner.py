import pandas as pd

class TransactionCleaner:
    def __init__(self):
        pass

    def assign_data(self, data):

        dataFrame= pd.DataFrame(data)
        self.data = dataFrame
    
    def remove_nulls(self):
        """Remove null values from the data."""
        self.data = self.data.dropna()
        return self.data

    def trim_whitespace(self):
        """Trim leading and trailing whitespace from string columns."""
        self.data = self.data.apply(
            lambda col: col.str.strip() if col.dtype == "object" else col
        )
        return self.data
    
    def convert_timestamp(self, column_name):
        """Convert a timestamp column to datetime format."""
        start_time = pd.Timestamp("2002-05-01 00:00:00")
        self.data["timestamp"] = start_time + pd.to_timedelta(self.data[column_name]-1, unit="h")
        return self.data
    
    def remove_duplicates(self):
        """Remove duplicate entries from the data."""
        self.data = self.data.drop_duplicates()
        return self.data
    
    def clean(self):
        """Perform all cleaning steps."""
        self.remove_nulls()
        self.trim_whitespace()
        self.remove_duplicates()
        if "timestamp" not in self.data.columns:
            self.convert_timestamp("step")
        return self.data