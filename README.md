# 🌍 Global Energy Data Analysis using Python and SQL

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Kislay%20Upadhyay-blue?logo=linkedin)](https://www.linkedin.com/in/kislay-upadhyay-18a225321)
[![GitHub Repository](https://img.shields.io/badge/GitHub-Repository-black?logo=github)](https://github.com/Kislay01/global-energy-data-analysis)
![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Pandas](https://img.shields.io/badge/Pandas-2.1.4-green)
![SQLite](https://img.shields.io/badge/SQLite-Database-lightgrey)
![License](https://img.shields.io/badge/License-MIT-yellow)

A **beginner-friendly data analysis and data engineering project** by [Kislay Upadhyay](https://github.com/Kislay01) that demonstrates how to analyze global energy consumption patterns using Python, SQL, and data visualization techniques.

🔗 **Repository:** [https://github.com/Kislay01/global-energy-data-analysis](https://github.com/Kislay01/global-energy-data-analysis)

## 📋 Table of Contents
- [Project Overview](#-project-overview)
- [Key Features](#-key-features)
- [Project Structure](#-project-structure)
- [Technologies Used](#-technologies-used)
- [Setup Instructions](#-setup-instructions)
- [How to Run](#-how-to-run)
- [SQL Queries](#-sql-queries)
- [Visualizations](#-visualizations)
- [Key Insights](#-key-insights)
- [Learning Outcomes](#-learning-outcomes)
- [Future Enhancements](#-future-enhancements)
- [Contributing](#-contributing)
- [License](#-license)

---

## 🎯 Project Overview

This project analyzes **global energy consumption data** from [Our World in Data (OWID)](https://github.com/owid/energy-data) to understand:
- Which countries lead in renewable energy adoption
- How global energy consumption has evolved over time
- The relationship between CO₂ emissions and renewable energy share

The project demonstrates a **complete data pipeline**:
1. **Extract** - Load CSV data
2. **Transform** - Clean and filter data using pandas
3. **Load** - Store data in a SQLite database
4. **Analyze** - Query data using SQL
5. **Visualize** - Create compelling charts and graphs

---

## ✨ Key Features

- ✅ **Data Cleaning Pipeline** - Handle missing values, filter key columns, and prepare data for analysis
- ✅ **SQL Database Creation** - Store cleaned data in SQLite with proper indexing
- ✅ **Complex SQL Queries** - Extract insights using aggregations, joins, and window functions
- ✅ **Data Visualization** - Create professional charts with matplotlib and seaborn
- ✅ **Modular Code Structure** - Organized scripts for easy maintenance and extension
- ✅ **Beginner-Friendly** - Well-commented code with clear explanations
- ✅ **Portfolio-Ready** - Perfect for GitHub and LinkedIn showcases

---

## 📁 Project Structure

```
energy-analysis/
│
├── data/                                   # Data directory
│   ├── owid-energy-data.csv               # Original dataset (download manually)
│   └── owid-energy-data-cleaned.csv       # Cleaned dataset (generated)
│
├── scripts/                                # Python scripts
│   ├── data_cleaning.py                   # Data cleaning pipeline
│   ├── load_to_sql.py                     # Database creation and loading
│   └── queries.sql                        # SQL queries for analysis
│
├── database/                               # SQLite database
│   └── energy.db                          # SQLite database file (generated)
│
├── visuals/                                # Visualization outputs
│   ├── 01_top_renewable_countries.png     # Top renewable countries chart
│   ├── 02_global_energy_trend.png         # Energy consumption trend
│   └── 03_co2_vs_renewable_correlation.png # CO₂ vs renewable correlation
│
├── analysis.ipynb                          # Main Jupyter notebook
├── requirements.txt                        # Python dependencies
└── README.md                               # This file
```

---

## 🛠 Technologies Used

### Programming Languages
- **Python 3.8+** - Core programming language

### Data Analysis & Manipulation
- **pandas** - Data manipulation and analysis
- **NumPy** - Numerical computing

### Database
- **SQLite** - Lightweight relational database
- **SQLAlchemy** - SQL toolkit and ORM

### Data Visualization
- **Matplotlib** - Static, animated, and interactive visualizations
- **Seaborn** - Statistical data visualization

### Development Environment
- **Jupyter Notebook** - Interactive development and documentation

---

## 🚀 Setup Instructions

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)
- Git (optional, for cloning)

### Step 1: Clone or Download the Repository
```bash
git clone https://github.com/Kislay01/global-energy-data-analysis.git
cd global-energy-data-analysis
```

### Step 2: Create a Virtual Environment (Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Download the Dataset
1. Visit [Our World in Data - Energy Dataset](https://github.com/owid/energy-data)
2. Download `owid-energy-data.csv`
3. Place the file in the `data/` folder

---

## ▶️ How to Run

### Option 1: Run Individual Scripts (Recommended for Learning)

#### Step 1: Clean the Data
```bash
python scripts/data_cleaning.py
```
**Output:** Creates `data/owid-energy-data-cleaned.csv`

#### Step 2: Load Data into SQLite Database
```bash
python scripts/load_to_sql.py
```
**Output:** Creates `database/energy.db`

#### Step 3: Run Analysis in Jupyter Notebook
```bash
jupyter notebook analysis.ipynb
```
**Output:** Interactive analysis with visualizations

---

### Option 2: Run Complete Analysis (Jupyter Notebook Only)

Open `analysis.ipynb` and run all cells sequentially. The notebook will:
1. Load and clean the data
2. Create the SQLite database
3. Execute SQL queries
4. Generate visualizations
5. Save plots to the `visuals/` folder

---

## 🔍 SQL Queries

### Query 1: Top 10 Countries with Highest Renewable Electricity Share

```sql
SELECT 
    country,
    year,
    ROUND(renewable_electricity_share, 2) as renewable_share_percent,
    ROUND(electricity_generation, 2) as total_electricity_twh
FROM energy_data
WHERE year = (SELECT MAX(year) FROM energy_data)
    AND renewable_electricity_share > 0
    AND country NOT LIKE '%World%'
ORDER BY renewable_electricity_share DESC
LIMIT 10;
```

**Purpose:** Identify countries leading in renewable energy adoption

---

### Query 2: Global Primary Energy Consumption Trend by Year

```sql
SELECT 
    year,
    ROUND(SUM(primary_energy_consumption), 2) as total_global_energy_twh,
    COUNT(DISTINCT country) as num_countries
FROM energy_data
WHERE primary_energy_consumption > 0
    AND country NOT LIKE '%World%'
GROUP BY year
ORDER BY year;
```

**Purpose:** Analyze how global energy consumption has evolved since 1980

---

### Query 3: CO₂ Emissions vs Renewable Share Correlation

```sql
SELECT 
    country,
    year,
    ROUND(co2_emissions, 2) as co2_million_tonnes,
    ROUND(renewable_electricity_share, 2) as renewable_share_percent,
    ROUND(co2_per_capita, 2) as co2_per_capita_tonnes
FROM energy_data
WHERE year >= 2000
    AND co2_emissions > 0
    AND renewable_electricity_share > 0
    AND population > 1000000
    AND country NOT LIKE '%World%'
ORDER BY year DESC, co2_emissions DESC;
```

**Purpose:** Examine the relationship between CO₂ emissions and renewable energy adoption

---

## 📊 Visualizations

### 1. Top 10 Countries by Renewable Electricity Share
![Top Renewable Countries](visuals/01_top_renewable_countries.png)

**Insights:**
- Nordic countries and nations with strong hydro resources dominate
- Some countries achieve 90%+ renewable electricity
- Geographic advantages play a crucial role

---

### 2. Global Energy Consumption Trend (1980-Present)
![Global Energy Trend](visuals/02_global_energy_trend.png)

**Insights:**
- Steady increase in global energy consumption
- Driven by population growth and economic development
- Recent stabilization in some developed regions

---

### 3. CO₂ Emissions vs Renewable Share Correlation
![CO2 vs Renewable](visuals/03_co2_vs_renewable_correlation.png)

**Insights:**
- Complex relationship between emissions and renewable share
- Total emissions influenced by population and industrial activity
- Per capita metrics provide better comparisons

---

## 💡 Key Insights

### 🌟 Main Findings

1. **Renewable Energy is Achievable**
   - Multiple countries demonstrate 70%+ renewable electricity shares
   - Hydropower, wind, and solar are key technologies

2. **Energy Consumption Continues to Grow**
   - Global energy consumption has increased significantly since 1980
   - Emerging economies drive much of this growth

3. **Decarbonization is Complex**
   - High renewable share doesn't automatically mean low emissions
   - Total emissions depend on population, industry, and development stage
   - Per capita emissions are more informative than total emissions

4. **Geographic Advantages Matter**
   - Countries with water resources excel in hydropower
   - Wind and solar are enabling transitions in other regions

5. **Policy and Investment are Critical**
   - Top performers have strong renewable energy policies
   - Sustained investment in infrastructure is essential

---

## 🎓 Learning Outcomes

By completing this project, you will learn:

### Data Skills
- ✅ Load and explore large datasets using pandas
- ✅ Clean data by handling missing values and outliers
- ✅ Filter and transform data for analysis

### SQL Skills
- ✅ Create and populate SQLite databases
- ✅ Write complex SQL queries with aggregations
- ✅ Use JOIN operations and subqueries
- ✅ Optimize queries with indexes

### Visualization Skills
- ✅ Create bar charts, line plots, and scatter plots
- ✅ Customize colors, labels, and styles
- ✅ Save visualizations to files

### Engineering Skills
- ✅ Structure projects with modular code
- ✅ Use virtual environments
- ✅ Document code with comments and README files
- ✅ Version control with Git

---

## 🚀 Future Enhancements

Ideas for extending this project:

- [ ] **Time Series Analysis** - Forecast future energy trends using ARIMA or Prophet
- [ ] **Interactive Dashboard** - Build a web dashboard with Plotly Dash or Streamlit
- [ ] **Geographic Visualizations** - Create world maps with energy data using Folium
- [ ] **Machine Learning** - Predict CO₂ emissions based on energy mix
- [ ] **API Integration** - Fetch live data from energy APIs
- [ ] **Advanced SQL** - Implement stored procedures and views
- [ ] **Cloud Deployment** - Deploy to AWS, Azure, or Google Cloud
- [ ] **Docker Containerization** - Package the project in Docker

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 📧 Contact

**Kislay Upadhyay**
- LinkedIn: [Connect on LinkedIn](https://www.linkedin.com/in/kislay-upadhyay-18a225321)
- GitHub: [@Kislay01](https://github.com/Kislay01)
- Repository: [global-energy-data-analysis](https://github.com/Kislay01/global-energy-data-analysis)

---

## 🙏 Acknowledgments

- **Data Source:** [Our World in Data](https://ourworldindata.org/energy) - Energy Dataset
- **Inspiration:** Data analysis and engineering best practices
- **Tools:** Python, pandas, SQLite, Matplotlib, Seaborn

---

## ⭐ Show Your Support

If you found this project helpful, please give it a ⭐ on GitHub!

---

**Made with ❤️ by [Kislay Upadhyay](https://github.com/Kislay01)**

**#DataAnalysis #DataEngineering #Python #SQL #DataVisualization**
