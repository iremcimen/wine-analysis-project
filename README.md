# Wine Quality Analysis

## 📌 Introduction
This project analyzes the **Wine Quality Dataset**, which contains physicochemical measurements of Portuguese red "Vinho Verde" wines.  
The dataset describes how various chemical components influence overall wine quality.  
It can be used for both **classification** and **regression** tasks.

### Dataset Features
The dataset includes the following columns:

1. fixed acidity  
2. volatile acidity  
3. citric acid  
4. residual sugar  
5. chlorides  
6. free sulfur dioxide  
7. total sulfur dioxide  
8. density  
9. pH  
10. sulphates  
11. alcohol  
12. quality (target)

### Work Plan
- Analyze and explore the dataset  
- Visualize feature distributions and relationships  
- Extract insights related to wine quality  

---

## 📊 Exploratory Data Analysis (EDA) – Final Results & Insights

### 1. Dataset Overview
- **Total Records:** 1,599 wine samples  
- **Total Features:** 11 physicochemical features + 1 target variable  
- **Missing Values:** None (complete dataset)  
- **Duplicate Rows:** Present → recommended to remove  
- **Quality Range:** 3 to 8  

---

### 2. Wine Quality Distribution
- **Most Common Qualities:** 5 and 6  
- **Lowest Quality:** 3  
- **Highest Quality:** 8  
- The quality variable resembles a **normal-like distribution**, with most wines rated average.

---

## ⭐ 3. Key Findings — Factors Affecting Wine Quality

### 🔼 3.1 High Impact Features (Positive Correlation)
#### **1. Alcohol — Strongest Predictor**
- Higher alcohol content strongly correlates with better quality.
- Quality 8 wines show significantly higher alcohol levels.
- Clear upward trend: quality ↑ → alcohol ↑.

#### **2. Sulphates**
- Moderate positive correlation.
- Acts as an antioxidant and antimicrobial agent.
- Slightly higher in good-quality wines.

#### **3. Citric Acid**
- Adds freshness and flavor.
- Mild positive correlation with quality.

---

### 🔽 3.2 Moderate Impact Features (Negative Correlation)
#### **4. Volatile Acidity — Strong Negative Impact**
- Higher values result in vinegar-like taste.
- One of the strongest quality detractors.

#### **5. Density**
- Slight negative correlation.
- Related to alcohol & sugar level.

---

### ➖ 3.3 Low Impact Features (Minimal Correlation)
- **Fixed Acidity:** Weak correlation  
- **Residual Sugar:** Very weak impact (Vinho Verde is typically dry)  
- **Chlorides:** Minimal impact  
- **Free Sulfur Dioxide:** Weak  
- **Total Sulfur Dioxide:** Limited effect  
- **pH:** Very weak correlation (common range 3.0–3.5)

---

## 📈 4. Statistical Insights

### Correlation Highlights
#### **Strongest Positive Correlations**
- Fixed acidity ↔ Citric acid (0.7)  
- Fixed acidity ↔ Density (0.7)  
- Free SO₂ ↔ Total SO₂ (0.7)  

#### **Strongest Negative Correlations**
- Fixed acidity ↔ pH (-0.7)  
- Alcohol ↔ Density (-0.5)  
- Citric acid ↔ Volatile acidity (-0.6)  

### Correlation with Quality
- **Positive:** Alcohol (+0.48), Sulphates (+0.25), Citric acid (+0.23)  
- **Negative:** Volatile acidity (-0.39), Density (-0.17)

---

## 📝 5. Conclusions & Recommendations

### ✔ For Wine Quality Prediction
1. **Most Important Predictors:** Alcohol and volatile acidity  
2. **Secondary Features:** Sulphates, citric acid  
3. **Low Importance:** pH, chlorides, sugar content  

### ✔ For Wine Production
1. Enhance fermentation to increase alcohol content  
2. Minimize volatile acidity to avoid unpleasant flavors  
3. Monitor sulphate and citric acid levels  
4. Maintain stable pH and sulfur dioxide levels  

### ✔ Data Quality Notes
- No missing values ✓  
- Duplicate entries should be removed  
- Imbalanced quality distribution (few samples for 3 and 8)  
- Future datasets should include more extreme-quality samples  

---

## 📉 6. Visualization Summary
The following visualizations were used during analysis:

- Distribution plots (histograms, KDE)  
- Boxplots (alcohol vs quality, acidity vs quality)  
- Scatter plots  
- Correlation heatmap  
- Pairwise relationships  

These charts highlighted meaningful differences in alcohol, volatile acidity, and sulphates across quality levels.

## 📊 Example Visualizations

### Wine Quality Distribution
<img src="plots/quality_frequency_sorted.png" width="450">

### Alcohol vs Quality
<img src="plots/alcohol_by_quality_boxplot.png" width="450">

### Correlation Heatmap
<img src="plots/correlation_heatmap.png" width="450">

### Density by Quality
<img src="plots/density_by_quality_boxplot.png" width="450">

### Volatile Acidity Distribution
<img src="plots/volatile_acidity_histogram.png" width="450">

### Chemical Elements Impact on Quality
<img src="plots/chemical_elements_impact.png" width="450">

---

## 🛠️ Technologies Used
- Python  
- Pandas  
- NumPy  
- Matplotlib  
- Seaborn  
- Plotly  