import time 
import os

class ConsoleApp:

    def __init__(self, data_manager: object, 
                 cleaner: object, 
                 feature_builder: object, 
                 risk_engine: object,
                 report_generator: object):
        
        self.data_manager = data_manager
        self.cleaner = cleaner
        self.feature_builder = feature_builder
        self.risk_engine = risk_engine
        self.report_generator = report_generator
        
    def clear_console(self):
        time.sleep(1)
        os.system('cls' if os.name == 'nt' else 'clear')

    def print_header(self):
        print("=" * 50)
        print("   🚀 FRAUD DETECTION CONSOLE APPLICATION")
        print("=" * 50)

    def main_menu(self):

        
        self.print_header()

        menu_items = [
            "Load dataset",
            "Clean and validate data",
            "Build features",
            "Score customers",
            "Flag suspicious transactions",
            "Export reports",
            "Display summary in console",
            "Exit application"
        ]
        
        for i, item in enumerate(menu_items, start=1):
            print(f" {i}. {item}")

        print("-" * 50)
        print(" 👉 Enter your choice (1-8): ", end="")
    
    def check_user_input(self, choice):
        try:
            choice = int(choice)
            if 1 <= choice <= 8:
                return choice
            else:
                print("\n❌ Invalid choice. Please select between 1 and 8.")
                self.clear_console()
                return None
        except ValueError:
            print("\n❌ Invalid input. Numbers only.")
            self.clear_console()
            return None

    def types_export_menu(self):
        print("Select report type to export:")
        print(" 1. CSV Reports")
        print(" 2. Summary of Top Risky Customers")
        print(" 👉 Enter your choice (1-2): ", end="")
        choice = input()
        try:
            choice = int(choice)
            if choice in [1, 2]:
                return choice
            else:
                print("\n❌ Invalid choice. Please select 1 or 2.")
                return None
        except ValueError:
            print("\n❌ Invalid input. Numbers only.")
            return None

    def types_of_csv(self):
        print("Select CSV report type to export:")
        print(" 1. Scored Customers")
        print(" 2. Flagged Transaction")
        print(" 👉 Enter your choice : ", end="")
        choice = input()
        try:
            choice = int(choice)
            if choice in [1, 2]:
                return choice
            else:
                print("\n❌ Invalid choice. Please select 1 or 2.")
                return None
        except ValueError:
            print("\n❌ Invalid input. Numbers only.")
            return None
     
    def run(self):
        
        running = True
        dataFrame = None
        features = None
        flagged_df = None
        scored_df = None
        while running:
            self.main_menu()
            choice = input()
            choice = self.check_user_input(choice)

            if choice is None:
                continue

            self.clear_console()

            if choice == 8:
                print("👋 Goodbye! Thanks for using the system.")
                running = False

            elif choice == 1:
                
                dataFrame = self.data_manager.load_dataset()

            elif choice == 2:
                print("🧹 Cleaning and validating data...")
                if dataFrame is not None:
                    self.cleaner.assign_data(dataFrame)
                    dataFrame = self.cleaner.clean()
                    print("Data cleaned successfully.")

                    print(dataFrame.duplicated().sum()," duplicate rows found after cleaning.")
                    print(dataFrame.isnull().sum().sum()," null values found after cleaning.")
                    print(dataFrame.info())
                    time.sleep(3)
                else:
                    print("No dataset loaded. Please load a dataset first.")

            elif choice == 3:
                print("⚙️ Building features...")

                if dataFrame is not None:
                    self.feature_builder.assign_df(dataFrame)
                    features = self.feature_builder.build_features()
                    if features is not None:
                        print("Features built successfully.")
                        print(features.head(20))
                        time.sleep(5)
                    else:
                        print("Feature building failed. Please ensure data is cleaned.")
                else:
                    print("No dataset loaded. Please load a dataset first.")

            elif choice == 4:
                print("📊 Scoring customers...")
                if features is not None:
                    self.risk_engine.assign_data(dataFrame)
                    scored_df = self.risk_engine.score_customers(features)
                    print("Customers scored successfully.")
                    print(scored_df.head(20))
                    time.sleep(5)
                else:
                    print("No features built. Please build features first.")

            elif choice == 5:
                print("🚨 Flagging suspicious transactions...")
                if dataFrame is not None:
                    flagged_df = self.risk_engine.flag_suspicious_transactions(dataFrame)
                    print("Suspicious transactions flagged successfully.")
                    print(flagged_df.head(20))
                    time.sleep(5)
                else:
                    print("No dataset loaded. Please load a dataset first.")

            elif choice == 6:
                first_choice = None
                second_choice = None
                first_choice = self.types_export_menu()
                if first_choice == 1:
                    second_choice = self.types_of_csv()

                if first_choice == 1 and second_choice ==1:
                    print("📁 Exporting CSV reports...")
                    success = self.report_generator.generate_csv(flagged_df, "flagged_transaction.csv")
                    if success:
                        print("CSV report exported successfully.")
                    else:
                        print("Failed to export CSV report. No data available.")
                elif first_choice == 1 and second_choice ==2:
                    print("📁 Exporting CSV reports...")
                    success = self.report_generator.generate_csv(scored_df, "scored_customers.csv")
                    if success:
                        print("CSV report exported successfully.")
                    else:
                        print("Failed to export CSV report. No data available.")
                elif first_choice == 2:
                    print("📁 Exporting summary of top risky customers...")
                    success = self.report_generator.summarizing_top_risky_customers(scored_df)
                    if success:
                        print("Summary exported successfully.")
                    else:
                        print("Failed to export summary. No data available.")

            elif choice == 7:
                print("📄 Displaying summary in console...")
                success = self.report_generator.show_report(scored_df)
                if not success:
                    print("Failed to display summary. No data available.")

                time.sleep(3)

            time.sleep(1)
            self.clear_console()