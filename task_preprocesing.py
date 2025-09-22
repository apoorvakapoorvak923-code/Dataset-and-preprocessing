# titanic_preprocessing_template.py

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
import os

# Suppress warnings
warnings.simplefilter(action='ignore', category=FutureWarning)

# 1. Check if the CSV file exists
csv_file = "train.csv"
if not os.path.isfile(csv_file):
    raise FileNotFoundError(f"{csv_file} not found. Please download it from Kaggle and place it in the folder.")

# 2. Load dataset
df = pd.read_csv(csv_file)

# 3. Basic info
print("First 5 rows:")
print(df.head())
print("\nDataset info:")
print(df.info())

# 4. Handle missing values
df['Age'] = df['Age'].fillna(df['Age'].mean())
df['Embarked'] = df['Embarked'].fillna(df['Embarked'].mode()[0])
df.drop(columns=['Cabin'], inplace=True)

# 5. Encode categorical variables
df['Sex'] = df['Sex'].map({'male': 0, 'female': 1})
df['Embarked'] = df['Embarked'].map({'S': 0, 'C': 1, 'Q': 2})

# 6. Save cleaned dataset
df.to_csv("titanic_cleaned.csv", index=False)
print("\n✅ Data cleaned and saved to titanic_cleaned.csv")

# 7. Visualization (optional)
sns.set(style="whitegrid")

plt.figure(figsize=(6,4))
sns.countplot(x='Survived', data=df)
plt.title('Survival Count')
plt.show()

plt.figure(figsize=(6,4))
sns.countplot(x='Survived', hue='Sex', data=df)
plt.title('Survival by Sex')
plt.show()
