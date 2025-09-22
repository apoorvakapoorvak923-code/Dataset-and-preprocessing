# Dataset-and-preprocessing
This repository contains a Python script for preprocessing the Titanic dataset from Kaggle. It performs essential data cleaning, encoding, and visualization to prepare the dataset for machine learning tasks.

📂 Dataset
The script expects the original Titanic training dataset (train.csv) from Kaggle's Titanic competition. Place the file in the root directory of this project before running the script.

📋 Features
✅ Checks for dataset presence

📊 Loads and displays basic dataset info

🧼 Handles missing values:

Fills missing Age with mean

Fills missing Embarked with mode

Drops Cabin column

🔢 Encodes categorical variables:

Sex: male → 0, female → 1

Embarked: S → 0, C → 1, Q → 2

💾 Saves cleaned dataset as titanic_cleaned.csv

📈 Optional visualizations:

Survival count

Survival by sex

🛠 Requirements
Install the required Python libraries using:

bash
pip install pandas numpy matplotlib seaborn
🚀 Usage
Run the script using:

bash
python titanic_preprocessing_template.py
Make sure train.csv is in the same directory.

📊 Output
Cleaned dataset saved as titanic_cleaned.csv

Two visualizations displayed:

Overall survival count
📁 File Structure
Code
├── titanic_preprocessing_template.py
├── train.csv  # Original dataset (user-provided)
├── titanic_cleaned.csv  # Output file
└── README.md
📌 Notes
This script is intended for educational and exploratory purposes.

For advanced modeling, consider additional feature engineering and validation.
