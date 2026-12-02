
# 📊 Superstore Executive Dashboard

An interactive Business Intelligence dashboard built with Python, Streamlit, Pandas, and Plotly to analyze sales performance, profitability, product categories, regional performance, and customer segments.

## 🎯 Project Overview

This project transforms the Superstore sales dataset into an interactive executive dashboard.

It allows users to explore business performance through interactive filters, KPI metrics, visualizations, and automatically generated business insights.

## ✨ Features

- Interactive sidebar filters for region, category, customer segment, year, and date range.
- KPI cards for sales, profit, orders, customers, and profit margin.
- Adjustable KPI targets and performance comparisons.
- Monthly sales and profit trend analysis.
- Product category performance analysis.
- Regional profitability analysis.
- Customer segment comparisons.
- Discount impact analysis.
- Automated business insights based on filtered data.
- Filtered dataset export as a CSV file.
- Custom Streamlit theme.

## 🛠️ Technologies Used

- Python
- Pandas
- Streamlit
- Plotly
- Git and GitHub

## 📁 Project Structure

```text
Executive-BI-Dashboard/
│
├── .streamlit/
│   └── config.toml
│
├── data/
│   └── Sample - Superstore.csv
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 📊 Dataset

The project uses the Sample Superstore dataset.

The dataset contains sales transactions, customer information, product categories, geographical information, discounts, and profits.

Source: [Superstore Dataset on Kaggle](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final)

## 🚀 Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/janaadel9work/superstore-executive-dashboard
```

### 2. Navigate to the project directory

```bash
cd superstore-executive-dashboard
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python -m streamlit run app.py
```

The dashboard will open in your browser at the local Streamlit address.

## 💡 Business Recommendations

Based on the dataset's observed performance:

1. **Review Furniture profitability:** Furniture generates substantial sales but has a comparatively low profit margin. Review pricing, costs, and discount policies to improve profitability.

2. **Evaluate discount strategies:** Analyze transactions with high discounts and negative profits. Adjust discount policies where they appear to reduce profitability without generating sufficient sales value.

3. **Build on strong product categories:** Technology and Office Supplies demonstrate stronger profitability than Furniture. Investigate their successful products and sales practices to identify opportunities for sustainable growth.

## 🖼️ Dashboard Preview

## 🖼️ Dashboard Preview

![Screenshot 346](Screenshots/Screenshot%20(346).png)

![Screenshot 347](Screenshots/Screenshot%20(347).png)

![Screenshot 348](Screenshots/Screenshot%20(348).png)

![Screenshot 349](Screenshots/Screenshot%20(349).png)

![Screenshot 350](Screenshots/Screenshot%20(350).png)

![Screenshot 351](Screenshots/Screenshot%20(351).png)


## 👩‍💻 Author

Developed as a Business Intelligence and Data Analysis project using Python and Streamlit.
