# Movie Review Sentiment Classification Using Machine Learning

## 1. Project Overview
This project classifies movie reviews into two categories:
- Positive
- Negative

It uses Machine Learning and Natural Language Processing (NLP).

## 2. Dataset
- Dataset: IMDb 50K Movie Reviews
- Source: Kaggle
- Original dataset: 50,000 reviews
- Selected dataset: 10,000 reviews
- Input column: review
- Output column: sentiment

## 3. Technologies Used
- Python
- Pandas
- Scikit-learn
- TF-IDF
- Logistic Regression
- Streamlit
- Joblib

## 4. Project Workflow
1. Load the dataset.
2. Select 10,000 random reviews.
3. Check and prepare the data.
4. Split the data into training and testing sets.
5. Convert text into numerical features using TF-IDF.
6. Train the Logistic Regression model.
7. Evaluate model performance.
8. Save the model and vectorizer.
9. Create a Streamlit application.

## 5. Model Performance
- Algorithm: Logistic Regression
- Training data: 80%
- Testing data: 20%
- Accuracy: 85.8%

## 6. How to Run the Project

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python -m streamlit run app.py
```

## 7. Project Structure
- dataset/ – Movie review dataset
- models/ – Saved machine learning model and vectorizer
- notebooks/ – Jupyter Notebook
- app.py – Streamlit application
- requirements.txt – Required libraries

## 8. Conclusion
This project demonstrates how Machine Learning and NLP can automatically classify movie reviews as positive or negative.