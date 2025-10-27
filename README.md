📋 Objective

Analyze and visualize sales data using Python, Pandas, and Matplotlib to gain insights into product performance, regional sales, and sales trends over time.

🛠 Tools & Technologies

Python 3.x

Pandas (for data manipulation)

Matplotlib (for data visualization)

VS Code / Jupyter Notebook

📂 Project Structure
📁 Task5_Sales_Analysis/
│
├── task5_sales_analysis.py     # Main analysis script
├── sales_data.csv              # Sample sales dataset
├── processed_sales_data.csv    # Output after analysis (auto-generated)
└── README.md                   # Project documentation

🚀 How to Run the Project
1️⃣ Clone the Repository
git clone https://github.com/yourusername/Task5_Sales_Analysis.git
cd Task5_Sales_Analysis

2️⃣ Install Required Libraries
pip install pandas matplotlib

3️⃣ Run the Script

Make sure your CSV file (sales_data.csv) is in the same folder, then run:

python task5_sales_analysis.py

📊 Analysis Performed

Data Exploration

Displayed first few rows of the dataset

Checked data types, missing values, and basic statistics

Data Analysis

Total sales by product

Total sales by region

Monthly sales trends (based on Date column)

Top 5 products by total sales

Data Visualization

Bar charts for product and region sales

Line chart for monthly trend

Pie chart for top products

📈 Sample Visualizations
Chart	Description
🟦 Bar Chart	Total Sales by Product
🟧 Horizontal Bar Chart	Sales by Region
🟩 Line Chart	Monthly Sales Trend
🟪 Pie Chart	Top 5 Products by Sales
💾 Output

Processed dataset saved as: processed_sales_data.csv

Visual charts displayed automatically (can also be saved as PNG files)

🧩 Key Concepts Covered

Pandas DataFrames

CSV file loading and inspection

Data grouping and aggregation (groupby())

Data filtering and cleaning

Visualization using Matplotlib