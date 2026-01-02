

class ReportGenerator:
    def __init__(self):
        
        pass

    def generate_csv(self, dataFrame: object, name: str) -> bool:
        # Placeholder for report generation logic
        
        if dataFrame is None:
            print("No data available to generate report.")
            return False

        dataFrame.to_csv("reports/"+name)
        return True

    def summarizing_top_risky_customers(self, dataFrame: object) -> bool:
        # Placeholder for summary generation logic
        
        if dataFrame is None:
            print("No data available to summarize.")
            return False
        
        top_risky = dataFrame.sort_values(by="risk_score", ascending=False).head(10)

        

        top_risky.to_csv("reports/top_risky_customers.txt",
                                sep="\t", 
                                header=True,
                                index=False,
                                encoding="utf-8")
        return True 
    
    def show_report(self, dataFrame: object):
        if dataFrame is None:
            print("No data available to summarize.")
            return False
        
        top_risky = dataFrame.sort_values(by="risk_score", ascending=False).head(10)

        top_risky 

        print(top_risky)
        return True