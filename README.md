
# AI Based Anomaly Detection Tool

This project is built for **DSWB-AHRI Hackathon** as a prototype tool for detecting anomalies in healthcare Clinical  or HDSS datasets using AI and visualization techniques.
An interactive and intelligent Streamlit-based web application for detecting, visualizing, and preprocessing anomalies in datasets. This tool enables both rule-based and AI-based anomaly detection methods, with flexible data cleaning and modeling capabilities.


##  Project Overview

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
      │
      ├── Data/                             # Sample and uploaded datasets
      ├── Pictures/                         # Images for UI or documentation
      ├── Server/                           # Core logic modules
      │   ├── Data_cleaning_functions/     # Modular cleaning functions
      │   │   ├── auto_standardize_dates.py
      │   │   ├── clean_non_standard_nulls.py
      │   │   ├── clean_text_columns.py
      │   │   ├── encode_and_scale.py
      │   │   ├── highmissing_imbalance.py
      │   │   ├── impute_missing_value.py
      │   │   └── split_bp_column.py
      │   ├── data_cleaning.py             # Calls and organizes cleaning steps
      │   ├── data_visualization.py        # Plots and visual insights
      │   ├── feature_engineering.py       # Scaling, encoding, etc.
      │   ├── modeling.py                  # ML models (classification/regression)
      │   ├── preprocessing.py             # Preprocessing orchestration
      │   ├── profile.py                   # Data profiling logic
      │   └── select_columns_by_type.py    # Data type identification
      │
      ├── Style/                            # Styling and CSS assets (if any)
      │
      ├── UI/                               # User Interface components
      │   ├── background.htm
      │   ├── header.py
      │   ├── home.py                       # Home screen 
      │   ├── load_data.py                 # File upload and data handling
      │   ├── navbar.py
      │   └── rule_based_ano.py            # Rule-based anomaly logic
      │
      ├─                          
      ├── app.py                            # Main Streamlit entry point
      ├── README.md                         # Overview and setup instructions
      └── requirements.txt                  # Python dependencies



##  Technologies Used

| Category               | Libraries/Tools                             |
|------------------------|---------------------------------------------|
| Programming language   | Python 3.10.11                               |
| Web App Framework      | [Streamlit](https://streamlit.io)           |
| Data Handling          | Pandas, OpenPyXL                            |
| Data Profiling         | ydata_profiling, streamlit_pandas_profiling |
| Visualization          | st_aggrid                                   |
| Frontend Styling       | Custom CSS (`styles.css`)                   |
| File Structure         | Modular UI Components (header, Navbar, footer, sidebar, dashboard), profile, load_data |

---
### Prerequisites

- Python 3.10.11

## 🔧 Installation

             ```bash
        // This was private Repo Which Both Me and My teammate contirubuted to it 
        git clone https://github.com/DSWBAHRIHackathon-2025/Group13.git   
        pip install -r requirements.txt

## ▶️ Running the AI based anomaly detection 
        streamlit run app.py

  Anomaly Detection Techniques 
         Z-Score and standard deviation 
         Inter-quartile range(IQR)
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
