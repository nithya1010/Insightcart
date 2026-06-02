# 🛒 InsightCart
### AI-Powered Supermarket Demand Prediction System

InsightCart is a machine learning-powered retail analytics application that predicts product demand based on customer purchase behavior, transaction details, and sales patterns. The project helps businesses make data-driven decisions by estimating the probability of high demand for products and supporting inventory planning.

---

## 📌 Project Overview

Retail businesses often face challenges in forecasting product demand accurately. Poor demand estimation can lead to overstocking, stock shortages, and revenue loss.

InsightCart addresses this problem by leveraging machine learning to analyze supermarket sales data and predict the likelihood of high product demand based on customer demographics, product information, and transaction characteristics.

---

## 🎯 Objectives

- Analyze supermarket sales data
- Identify customer purchasing patterns
- Understand product demand behavior
- Build a machine learning model for demand prediction
- Generate probability-based demand forecasts
- Develop an interactive Streamlit dashboard

---

## 📊 Dataset

The project uses the **Supermarket Sales Dataset** from Kaggle.

### Dataset Features

- Branch
- City
- Customer Type
- Gender
- Product Line
- Unit Price
- Quantity
- Payment Method
- Customer Rating
- Date
- Time
- Tax
- Gross Income

### Dataset Size

- 1000 Records
- 17 Features

---

## 🔍 Exploratory Data Analysis (EDA)

Several analyses were performed to understand business trends:

### Product Analysis
- Best-selling product categories
- Revenue contribution by product line

### Customer Analysis
- Member vs Normal customers
- Gender-based purchasing behavior

### Sales Analysis
- City-wise sales performance
- Hour-wise sales trends
- Payment method preferences

### Rating Analysis
- Customer satisfaction distribution

---

## ⚙️ Data Preprocessing

The following preprocessing steps were performed:

- Missing value analysis
- Duplicate record analysis
- Date conversion
- Time conversion
- Feature engineering
- Label encoding
- Feature selection

### Engineered Features

- Year
- Month
- Day
- Hour
- Demand Level

---

## 🤖 Machine Learning Models

Multiple machine learning algorithms were trained and evaluated:

### Models Tested

- Logistic Regression
- Decision Tree Classifier
- Random Forest Classifier

### Final Model

✅ Random Forest Classifier

The final model was selected based on overall performance and prediction capability.

---

## 📈 Feature Importance Analysis

The model identified the following important factors influencing demand:

1. Quantity Purchased
2. Unit Price
3. Customer Rating
4. Purchase Day
5. Purchase Hour

These insights can assist businesses in improving inventory planning and marketing strategies.

---

## 🎯 Prediction System

The application predicts:

### High Demand Probability

Example Output:

```text
High Demand Probability: 92.4%

Low Demand Probability: 7.6%
```

Demand predictions are displayed as probabilities instead of simple binary classifications, providing more actionable business insights.

---

## 💻 Streamlit Dashboard

The project includes an interactive Streamlit dashboard where users can:

- Enter customer information
- Select product details
- Specify transaction characteristics
- Generate demand probability predictions
- View prediction results in real-time

---

## 🛠️ Tech Stack

### Programming Language
- Python

### Libraries
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-Learn
- Joblib
- Streamlit

### Machine Learning
- Random Forest Classifier

---

## 📂 Project Structure

```text
InsightCart
│
├── data
│   └── supermarket_sales.csv
│
├── models
│   ├── best_model.pkl
│   └── feature_columns.pkl
│
├── notebooks
│   └── InsightCart.ipynb
│
├── streamlit_app
│   └── app.py
│
├── reports
├── screenshots
└── README.md
```

---

## 🚀 How to Run

### Clone Repository

```bash
git clone <repository-url>
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Streamlit Application

```bash
cd streamlit_app
streamlit run app.py
```

---

## 📋 Business Impact

InsightCart helps businesses:

- Improve demand forecasting
- Support inventory management
- Understand customer behavior
- Reduce stock-related losses
- Enable data-driven decision making

---

## 🔮 Future Enhancements

- Inventory optimization recommendations
- Advanced demand forecasting
- Multi-store analytics
- Interactive business intelligence dashboard
- Cloud deployment
- Real-time prediction API

---

## 👩‍💻 Author

**Nithya**

Computer Science and Business Systems (CSBS)

Machine Learning | Data Science | Full Stack Development

---

⭐ If you found this project useful, consider giving it a star on GitHub.