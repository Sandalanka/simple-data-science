# 📊 Data Science Mastery: Complete Analysis Pipeline

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![Pandas](https://img.shields.io/badge/Pandas-2.0%2B-green.svg)](https://pandas.pydata.org/)
[![NumPy](https://img.shields.io/badge/NumPy-1.24%2B-red.svg)](https://numpy.org/)
[![Scikit-learn](https://img.shields.io/badge/Scikit--learn-1.3%2B-orange.svg)](https://scikit-learn.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## 🎯 Project Overview

A comprehensive, production-ready data science project covering **everything from data cleaning to advanced regression analysis**. Perfect for data science beginners and portfolio building.

### ✅ Topics Implemented

| Category | Techniques & Methods |
|----------|---------------------|
| 🧹 **Data Cleaning** | Missing value imputation, duplicate removal, outlier detection |
| 🔄 **Preprocessing** | Standardization, Normalization, Binning, Dummy/One-Hot Encoding |
| 📊 **EDA** | Box Plots, Grouping, Value Counts, Statistical Description |
| 📈 **Correlation** | Pearson Correlation Coefficient, P-value analysis |
| 🔬 **Statistical Tests** | ANOVA (Analysis of Variance) |
| 🤖 **Regression Models** | Simple Linear, Multiple Linear, Polynomial Regression |
| 🏭 **Pipelines** | Scikit-learn Pipeline for PolynomialFeatures + Regression |
| 📉 **Evaluation Metrics** | R² Score, Mean Squared Error (MSE) |
| 🔄 **Cross-Validation** | K-Fold Cross Validation (5-fold) |
| ⚠️ **Model Diagnosis** | Overfitting vs Underfitting detection |

## 📁 Repository Structure


# 📊 Data Science Basics with Python (NumPy & Pandas)

A beginner-friendly project covering essential **Data Science concepts** using Python, including **data cleaning, analysis, visualization, and regression modeling**.

---

## 🚀 Overview

This project demonstrates:

* Data Cleaning & Preprocessing
* Exploratory Data Analysis (EDA)
* Statistical Analysis
* Machine Learning Basics
* Model Evaluation Techniques

---

## 🛠️ Technologies

* Python 3.x
* NumPy
* Pandas
* Matplotlib
* Seaborn
* Scikit-learn
* SciPy

---

## 📂 Project Structure

```
data-science-basics/
│── data/
│   └── dataset.csv
│── notebook/
│   └── analysis.ipynb
│── images/
│   ├── boxplot.png
│   ├── heatmap.png
│── README.md
│── requirements.txt
```

---

## 🧹 Data Cleaning

```python
import pandas as pd
import numpy as np

df = pd.read_csv('data/dataset.csv')

# Handle missing values
df = df.dropna()

# Standardization
df['col_std'] = (df['col'] - df['col'].mean()) / df['col'].std()

# Normalization
df['col_norm'] = (df['col'] - df['col'].min()) / (df['col'].max() - df['col'].min())

# Binning
df['bins'] = pd.cut(df['col'], bins=3, labels=['Low','Medium','High'])

# Dummy Variables
df = pd.get_dummies(df, columns=['category'])
```

---

## 📊 Exploratory Data Analysis (EDA)

```python
# Summary
df.describe()

# Value counts
df['category'].value_counts()

# Grouping
df.groupby('category').mean()
```

---

## 📉 Correlation Analysis

### Pearson Correlation & P-value

```python
from scipy.stats import pearsonr

corr, p_value = pearsonr(df['x'], df['y'])
print(corr, p_value)
```

---

## 📦 Box Plot

```python
import seaborn as sns
import matplotlib.pyplot as plt

sns.boxplot(x='category', y='value', data=df)
plt.savefig('images/boxplot.png')
```

![Box Plot](images/boxplot.png)

---

## 🔥 Correlation Heatmap

```python
import seaborn as sns

corr_matrix = df.corr()

sns.heatmap(corr_matrix, annot=True)
plt.savefig('images/heatmap.png')
```

![Heatmap](images/heatmap.png)

---

## 🧪 ANOVA Test

```python
from scipy import stats

f_val, p_val = stats.f_oneway(group1, group2, group3)
print(f_val, p_val)
```

---

## 📈 Regression Models

### Simple Linear Regression

```python
from sklearn.linear_model import LinearRegression

X = df[['feature']]
y = df['target']

model = LinearRegression()
model.fit(X, y)

y_pred = model.predict(X)
```

---

### Multiple Linear Regression

```python
X = df[['f1', 'f2', 'f3']]
model.fit(X, y)
```

---

### Polynomial Regression

```python
from sklearn.preprocessing import PolynomialFeatures

poly = PolynomialFeatures(degree=2)
X_poly = poly.fit_transform(X)

model.fit(X_poly, y)
```

---

## ⚙️ Pipeline

```python
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

pipeline = Pipeline([
    ('scale', StandardScaler()),
    ('model', LinearRegression())
])

pipeline.fit(X, y)
```

---

## 📏 Model Evaluation

```python
from sklearn.metrics import r2_score, mean_squared_error

r2 = r2_score(y, y_pred)
mse = mean_squared_error(y, y_pred)

print("R2:", r2)
print("MSE:", mse)
```

---

## 🔁 Cross Validation

```python
from sklearn.model_selection import cross_val_score

scores = cross_val_score(model, X, y, cv=5)
print(scores.mean())
```

---

## ⚠️ Overfitting vs Underfitting

* **Overfitting** → High training accuracy, low testing accuracy
* **Underfitting** → Poor performance on both

---

## ▶️ Run Project

```bash
git clone https://github.com/your-username/data-science-basics.git
cd data-science-basics
pip install -r requirements.txt
jupyter notebook
```

---

## 📦 Requirements

```
numpy
pandas
matplotlib
seaborn
scikit-learn
scipy
```

---

## 🎯 Learning Outcomes

* Data preprocessing techniques
* Statistical analysis
* Regression modeling
* Model evaluation
* Practical data science workflow

---

## 👨‍💻 Author

Sandalanka
Backend Developer → Data Science Learner

---

## ⭐ Support

Give a ⭐ if this helped you!
