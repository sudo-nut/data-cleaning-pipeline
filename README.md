# Data Cleaning & ETL Pipeline (Python + Pandas)

This project demonstrates a beginner-friendly **data cleaning and transformation pipeline** using Python and Pandas. It is designed to simulate the core tasks of a Data Engineer: extracting raw data, cleaning it, transforming formats, and exporting it for analytics or storage.

---

## 🔍 Project Overview
This pipeline performs:

- Loading raw CSV data  
- Cleaning (remove duplicates, handle missing values)  
- Standardizing column names  
- Converting data types  
- Exporting cleaned data into **Parquet format**  
- Organized project structure for real-world Data Engineering workflow  

---

## 📦 Tech Stack
- Python 3  
- Pandas  
- Parquet (pyarrow)  
- GitHub (version control)

---

## 📁 Project Structure

data-cleaning-pipeline/
│
├── data/
│ └── raw.csv # Raw input data
│
├── scripts/
│ └── clean_data.py # Python script to clean data
│
├── output/ # Cleaned output files
│
└── README.md # Project documentation

---

## ▶️ How to Run the Project

### 1. Install requirements
pip install pandas pyarrow


### 2. Place your raw dataset
Put your dataset inside `/data/raw.csv`.

### 3. Run the cleaning script
python scripts/clean_data.py


### 4. Output
A cleaned Parquet file will be generated inside `/output/cleaned.parquet`.

---

## 🧼 What the Cleaning Script Does
- Converts column names to lowercase  
- Removes spaces & special characters  
- Drops duplicate rows  
- Forward-fills missing values  
- Converts output into compressed Parquet file  

---

## 📊 Example Use Cases
This pipeline can be used for:

- Preparing data for data warehouse  
- Getting datasets ready for dashboards  
- Pre-processing data for ML models  
- Learning basic Data Engineering skills  

---

## 📈 Next Improvements (Future Work)
- Load data from API  
- Schedule with Airflow  
- Save to database (PostgreSQL)  
- Add validation checks  
- Add Docker support  

---

## 👨‍💻 Author
Created by **musje** — beginner Data Engineering practice project.
