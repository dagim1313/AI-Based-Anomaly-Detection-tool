
# 🧠 AI Based Anomaly Detection Tool

This project is built for **AHRI Hackathon** as a prototype tool for detecting anomalies in healthcare or research datasets using AI and visualization techniques.
An interactive and intelligent Streamlit-based web application for detecting, visualizing, and preprocessing anomalies in datasets. This tool enables both rule-based and AI-based anomaly detection methods, with flexible data cleaning and modeling capabilities.


## 🚀 Project Overview

- Upload `.csv` or `.xlsx` datasets
- 📊 Data profiling 
- 🧹 Customizable data cleaning & preprocessing
- ⚙️ Feature engineering (encoding, scaling)
- 🔍 Rule-Based & AI-Based anomaly detection
- 📈 Interactive data visualizations
- 🧠 Built-in ML model training and evaluation
---
## Project Structure
Group13/
├── Data/                        # Sample and uploaded datasets
├── Pictures/                   # Images used in the app or documentation
├── Server/                     # Core backend logic
│   ├── Data_cleaning_functions/ # Modular cleaning scripts
│   │   ├── auto_standardize_dates.py
│   │   ├── clean_non_standard_nulls.py
│   │   ├── clean_text_columns.py
│   │   ├── encode_and_scale.py
│   │   ├── highmissing_imbalance.py
│   │   ├── impute_missing_value.py
│   │   └── split_bp_column.py
│   ├── data_cleaning.py
│   ├── feature_engineering.py
│   ├── modeling.py
│   ├── preprocessing.py
│   ├── profile.py
│   ├── data_visualization.py
│   └── select_columns_by_type.py
├── Style/                      # Custom styles (if any)
├── UI/                         # UI components
│   ├── background.htm
│   ├── header.py
│   ├── home.py 
│   ├── load_data.py
│   ├── navbar.py
│   └── rule_based_ano.py
├── app.py                      # Main Streamlit app
├── requirements.txt            # Python dependencies
└── README.md                   # Project documentation


## 🛠️ Technologies Used

| Category               | Libraries/Tools                             |
|------------------------|---------------------------------------------|
| Programming language   | Python 3.12.6                               |
| Web App Framework      | [Streamlit](https://streamlit.io)           |
| Data Handling          | Pandas, OpenPyXL                            |
| Data Profiling         | ydata_profiling, streamlit_pandas_profiling |
| Visualization          | st_aggrid                                   |
| Frontend Styling       | Custom CSS (`styles.css`)                   |
| File Structure         | Modular UI Components (header, Navbar, footer, sidebar, dashboard), profile, load_data |

---
### Prerequisites

- Python 3.10.11/3.12.6

- 
## 🔧 Installation
  Clone the repository
    ```bash
    git clone https://github.com/DSWBAHRIHackathon-2025/Group13.git
  Install dependencies
    pip install -r requirements.txt

## ▶️ Running the AI based anomaly detection 
   streamlit run app.py

🧠 Anomaly Detection Techniques
    Ensembled Unsupervised Machine learning techinics were used including:
         Isolation Forest
         One-Class SVM
         Local Outlier Factor
         KNN,
         AvgKNN
##Functional Workflow
    Upload Dataset (CSV or Excel)

        Profile Data: Inspect data types, nulls, unique values
        
        Preprocess: Handle missing values, clean text, format dates, handel imbalance class
        
        Feature Engineer: Scale/encode columns
        
        Detect Anomalies: Rule-based or AI-based
        
        Visualize Results: Distribution plots, scatter plots, and more
        
        Modeling: using ensemble unsupervised based on majority decision
