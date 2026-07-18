# 🤖 AI SQL Assistant

An AI-powered SQL Assistant that converts natural language questions into SQL queries using Ollama and executes them on a SQLite database.

---

## 🚀 Features

- ✅ Natural Language to SQL
- ✅ SQL Query Execution
- ✅ SQL Explanation
- ✅ SQLite Database Support
- ✅ Dashboard Metrics
- ✅ Query History
- ✅ Query Logging
- ✅ Interactive Charts
- ✅ CSV Export
- ✅ Excel Export
- ✅ Multiple LLM Selection
- ✅ Streamlit User Interface

---

## 🛠 Tech Stack

- Python
- Streamlit
- SQLite
- Ollama
- Pandas
- Plotly
- OpenPyXL

---

## 📂 Project Structure
ai_sql_Assistant/
│
├── app.py                      # Main Streamlit Application
├── requirements.txt            # Python dependencies
├── README.md                   # Project documentation
├── .gitignore                  # Ignore unnecessary files
├── LICENSE                     
│
├── assets/                     # Screenshots for README
│   ├── home.png
│   ├── dashboard.png
│   ├── query_result.png
│   ├── chart.png
│   └── query_logs.png
│
├── database/
│   ├── company.db
│   └── create_database.py      # Creates sample database
│
├── logs/
│   └── query_logs.csv
│
├── data/                       # CSV datasets
│   ├── employees.csv
│   ├── customers.csv
│   └── orders.csv
│
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── database.py
│   ├── dashboard.py
│   ├── query_executor.py
│   ├── sql_generator.py
│   ├── validator.py
│   ├── explainer.py
│   ├── logger.py
│   ├── history.py
│   ├── charts.py
│   ├── exports.py
│   └── utils.py
│
└── tests/
    ├── test_dashboard.py
    ├── test_query_executor.py
    ├── test_logger.py
    ├── test_database.py
    └── test_validator.py



## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/your-username/ai_sql_Assistant.git
```

### Change Directory

```bash
cd ai_sql_Assistant
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows

```bash
venv\Scripts\activate
```

Linux / macOS

```bash
source venv/bin/activate
```

### Install Requirements

```bash
pip install -r requirements.txt
```

---

## ▶️ Run Application

```bash
streamlit run app.py
```

---

## 📷 Screenshots

### Home Page

![Home](assets/home.png)

### Dashboard

![Dashboard](assets/metrics.png)

### SQL Result

![SQL](assets/sql_result.png)

### Charts

![Chart](assets/chart.png)


## 🔮 Future Improvements

- PostgreSQL Support
- MySQL Support
- Database Upload
- User Authentication
- Role-Based Access
- SQL Optimization Suggestions
- AI Chat Memory

---

## 👨‍💻 Author

Roopa Venkatraju
