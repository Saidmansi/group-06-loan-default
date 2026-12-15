 Code Review 

# Introduction

# Code Review – Loan Default Prediction

## 1. Introduction

This code review evaluates the original Loan Default Prediction notebook, which uses a Random Forest Classifier to predict whether a customer will default on a loan.

The review focuses on four main areas: Code Quality, Reproducibility, Data Handling, and Evaluation. It also considers important Principles of Good Code, including readability, simplicity, modularity, consistency, and maintainability.



##  Code Quality

### Finding 1: Hard-coded File Path

Problem: The notebook uses an absolute file path to load the dataset:
loans = pd.read_csv("/home/student/loans/06_credit_default.csv")
We can use a relative file path or a configurable dataset path.



### Finding 2: Unused Imports

Problem: NumPy and Matplotlib are imported but are not used in the notebook.

**Why it matters:** Unnecessary imports make the code less clean and create extra dependencies.

**Suggested Fix:** Remove unused imports.



### Finding 3: Lack of Modularity

Problem: All operations, including data loading, preprocessing, training, and evaluation, are written directly in sequential notebook cells without separate functions.

**Suggested Fix:** Organize repeated or logically separate operations into functions, such as `load_data()`, `preprocess_data()`, `train_model()`, and `evaluate_model()`.



### Finding 4: Unclear Variable Names

Problem: Some variable names are too short or unclear, such as `m`, `pr`, and `imp`.

**Why it matters:** Unclear names make the code harder to understand, especially for other developers reviewing the project.

**Suggested Fix:** Use descriptive names such as `model`, `predictions`, and `feature_importances`.



### Finding 5: Missing Code Documentation

Problem: The notebook contains very few explanatory comments or markdown descriptions explaining the purpose of each step.

**Why it matters:** Other developers may find it difficult to understand the workflow and the reasons behind specific operations.

**Suggested Fix:** Add meaningful markdown sections and comments to explain important steps.



### Finding 6: Hard-coded Model Parameters

Problem: The Random Forest parameters are specified in the model definition:


RandomForestClassifier(n_estimators=300, max_depth=15)

**Why it matters:** The reasons for choosing these values are not explained, making experimentation and maintenance less flexible.

**Suggested Fix:** Document the parameter choices and consider using a structured configuration or hyperparameter tuning process.





### Finding 7: No Fixed Random State

Problem: Neither `train_test_split()` nor `RandomForestClassifier()` specifies a `random_state`.

**Why it matters:** Different executions may produce different training/testing splits and model results. This makes experiments difficult to reproduce.

**Suggested Fix:** Set a fixed `random_state` in both functions.


### Finding 8: No Stratified Train-Test Split

Problem: The `train_test_split()` function does not use the `stratify` parameter.

**Why it matters:** The distribution of default and non-default cases may differ between the training and testing datasets, especially because the target classes are imbalanced.

**Suggested Fix:** Use `stratify=y` to preserve the target class distribution in both datasets.




### Finding 9: Missing Values Are Handled Before Data Splitting

**Problem:** Missing numeric values are filled using the mean of the entire dataset before splitting:

```python
loans = loans.fillna(loans.mean(numeric_only=True))
```

**Why it matters:** The mean is calculated using both training and testing data. This introduces data leakage because information from the test set influences preprocessing.

**Suggested Fix:** Split the data first, calculate imputation values using the training data only, and apply the same values to the test data.



### Finding 10: Duplicate Records

Problem: The dataset contains 30 duplicated rows.

**Why it matters:** Duplicate records may influence model training and evaluation. Identical records appearing in both training and testing datasets can make the evaluation overly optimistic.

**Suggested Fix:** Investigate duplicated records and remove confirmed duplicates before training, using an appropriate cleaning procedure.



### Finding 11: Inconsistent Categorical Values

Problem: The `region` column contains inconsistent formatting, including uppercase letters, lowercase letters, and extra spaces.

For example:

- `East`
- `east`
- `EAST`
- ` East`

The dataset contains 20 distinct values instead of the four expected region names.

**Why it matters:** Different representations of the same region are treated as separate categories during one-hot encoding.

**Suggested Fix:** Remove extra spaces and standardize letter case before applying `pd.get_dummies()`.


### Finding 12: Suspicious Values in Numeric Columns

Problem:The dataset contains unusual values, including:

- Age values of 0 and 150.
- Credit score values of 0 and 999.

**Why it matters:** These values may represent data-entry errors or special placeholder values. They could affect the model's ability to learn meaningful patterns.

**Suggested Fix:** Investigate these values, verify valid ranges, and determine whether correction or removal is appropriate.




##  Overall Conclusion

The notebook provides a basic implementation of a Random Forest model for loan default prediction. However, the review identifies several areas that require improvement.

The most important issues include hard-coded file paths, lack of reproducibility, data leakage during missing-value imputation, duplicated records, inconsistent categorical values, suspicious numeric values, and imbalanced target classes.

The notebook also needs more comprehensive evaluation methods to better assess its ability to identify customers who may default.

Addressing these findings in the next development phase can improve code quality, data reliability, reproducibility, and model evaluation.



