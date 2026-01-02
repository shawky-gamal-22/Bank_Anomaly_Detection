# 🚀 Bank Anomaly Detection System

A robust, object-oriented Python application designed to detect fraudulent patterns and financial anomalies in banking transactions. This project utilizes statistical methods like **Z-Score** and **Rolling Averages** to identify high-risk customers and suspicious behaviors.

---

## 📌 Project Overview
This system processes financial transaction data through a structured pipeline to identify potential fraud. It transforms raw transaction steps into human-readable timeframes and calculates behavioral metrics to flag anomalies.



## 🛠️ SOLID Architecture
The project is built with **Clean Code** principles to ensure maintainability and scalability:

* **S (Single Responsibility):** Each class has one job (e.g., `TransactionCleaner` only cleans, `RiskEngine` only scores).
* **O (Open/Closed):** New detection logic (like Machine Learning models) can be added by extending the engine without modifying the core app.
* **L (Liskov Substitution):** Components are interchangeable via standard interfaces.
* **I (Interface Segregation):** Classes only depend on the data they need.
* **D (Dependency Inversion):** `ConsoleApp` uses Dependency Injection to receive its tools, making it decoupled and testable.



---

## 📊 Detection Logic & Features
The system calculates the following features to determine risk:
* **Transaction Velocity:** Average number of transactions per day (based on 24-hour steps).
* **Rolling Mean:** A moving average of the last 3 transactions to detect sudden spikes in spending.
* **Weighted Risk Score:**
    $$RiskScore = (0.7 \times |Z_{Amount}|) + (0.3 \times |Z_{Velocity}|)$$

### Risk Classification:
| Level | Criteria | Action |
| :--- | :--- | :--- |
| **Critical** | Risk Score ≥ 3.0 | Immediate Account Flag |
| **High** | 2.0 ≤ Risk Score < 3.0 | Manual Review Required |
| **Medium** | 1.0 ≤ Risk Score < 2.0 | Monitor Activity |
| **Low** | Risk Score < 1.0 | Normal Activity |



---

## 🚀 How to Use

### 1. Installation
```bash
git clone [https://github.com/shawky-gamal-22/Bank_Anomaly_Detection.git](https://github.com/shawky-gamal-22/Bank_Anomaly_Detection.git)
cd Bank_Anomaly_Detection
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Run The Application

```bash
python main.py
```

### 3. Workflow
1. Load Dataset: Import your `.csv` file.
2. Clean Data: Remove duplicates and handle missing values.
3. Build Features: Generate behavioral metrics.
4. Score & Flag: Identify risky customers and tag their transactions.
5. Export: Save the results to the reports/ folder.


---

## 📂Project Structure
* `src/data_manager.py`: Handles file I/O operations.
* `src/cleaner.py`: Performs data validation and cleaning.
* `src/feature_builder.py`: Computes Velocity and Rolling statistics.
* `src/risk_engine.py`: Calculates Z-Scores and assigns Risk Bands.
* `src/report_generator.py`: Exports data to CSV and Console.
* `src/console_app.py`: Orchestrates the UI flow.

---
## 👤 Author
Shawky Gamal Mohamed
* GitHub: [@shawky-gamal-22](https://github.com/shawky-gamal-22)
* Focus: AI Engineering & Backend Development.