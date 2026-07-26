# 🚆 Train Survival Prediction using Machine Learning

## 📌 Project Overview

This project develops a **Machine Learning model** to predict whether a passenger survived based on demographic and travel-related features. The dataset is cleaned, preprocessed, analyzed, and used to train classification models that estimate passenger survival.

The project demonstrates a complete machine learning workflow, from data preprocessing to model evaluation.

---

## 🎯 Objectives

* Load and inspect the dataset.
* Handle missing values and duplicate records.
* Perform exploratory data analysis (EDA).
* Encode categorical variables.
* Scale numerical features where required.
* Split the dataset into training and testing sets.
* Train and compare machine learning classification models.
* Evaluate model performance using standard metrics.
* Predict passenger survival.

---

## 🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Scikit-learn

---

## 📂 Project Structure

```text
Train-Survival-Prediction/
│
├── train.csv                 # Training dataset
├── test.csv                  # Test dataset (optional)
├── train_survival.ipynb      # Jupyter Notebook
├── README.md                 # Project documentation
└── requirements.txt          # Required Python libraries
```

---

## 📊 Dataset Features

Typical features include:

* PassengerId
* Survived (Target Variable)
* Pclass
* Name
* Sex
* Age
* SibSp
* Parch
* Ticket
* Fare
* Cabin
* Embarked

**Target Variable**

* `Survived`

  * 0 = Did Not Survive
  * 1 = Survived

---

## 🔧 Data Preprocessing

The following preprocessing steps were performed:

* Inspected the dataset using `head()`, `info()`, and `describe()`
* Checked for missing values
* Filled or removed missing data
* Removed duplicate records
* Encoded categorical variables
* Converted data into machine-learning-ready format

---

## 📈 Exploratory Data Analysis

The notebook includes visualizations such as:

* Survival Count
* Survival by Gender
* Survival by Passenger Class
* Age Distribution
* Fare Distribution
* Correlation Heatmap (if included)

---

## 🤖 Machine Learning Models

Examples of models used include:

* Logistic Regression
* Decision Tree Classifier
* Random Forest Classifier
* K-Nearest Neighbors (optional)

---

## 📏 Model Evaluation

The trained model is evaluated using:

* Accuracy Score
* Precision
* Recall
* F1 Score
* Confusion Matrix

---

## 🚀 How to Run

### Clone the repository

```bash
git clone <repository-url>
```

### Navigate to the project folder

```bash
cd Train-Survival-Prediction
```

### Install dependencies

```bash
pip install pandas numpy matplotlib scikit-learn
```

### Launch Jupyter Notebook

```bash
jupyter notebook
```

Open **train_survival.ipynb** and run all cells.

---

## 📈 Expected Workflow

1. Load the dataset
2. Inspect the data
3. Clean and preprocess the dataset
4. Perform exploratory data analysis
5. Train machine learning models
6. Evaluate model performance
7. Predict passenger survival

---

## 📌 Sample Results

Depending on the model and preprocessing steps, classification accuracy is typically between **75% and 85%** on the Titanic dataset.

---

## 🎓 Learning Outcomes

This project demonstrates how to:

* Clean real-world datasets
* Handle missing values
* Encode categorical features
* Perform exploratory data analysis
* Train classification models
* Evaluate machine learning performance
* Make predictions on unseen data

---

## 👨‍💻 Author

**Aditya**

---

## 📄 License

This project is intended for educational and learning purposes.
