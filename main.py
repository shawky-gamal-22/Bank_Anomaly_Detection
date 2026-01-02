from src import ConsoleApp, DataManager, TransactionCleaner,FeatureBuilder, RiskEngine, ReportGenerator



if __name__ == "__main__":

    data_manager = DataManager()
    cleaner = TransactionCleaner()
    feature_builder = FeatureBuilder()
    risk_engine = RiskEngine()
    report_generator = ReportGenerator()
    
    app = ConsoleApp(data_manager, cleaner,feature_builder, risk_engine, report_generator)
    app.run()

