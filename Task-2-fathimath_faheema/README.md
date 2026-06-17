Iris Flower Classification Using K-Nearest Neighbors (KNN)

Project Overview

This project was developed as part of the DecodeLabs AI Internship Program. The objective is to build a classification model that can accurately classify iris flowers into different species based on their physical measurements.

Dataset

The project uses the Iris Dataset, a popular dataset in machine learning containing:

- 150 flower samples
- 4 features:
  - Sepal Length
  - Sepal Width
  - Petal Length
  - Petal Width
- 3 flower species:
  - Setosa
  - Versicolor
  - Virginica

Technologies Used

- Python
- Scikit-learn

Machine Learning Workflow

1. Load and Understand the Dataset

The Iris dataset is loaded using Scikit-learn and basic information such as dataset size, number of features, and class names is displayed.

2. Split the Dataset

The dataset is divided into:

- 80% Training Data
- 20% Testing Data

3. Feature Scaling

StandardScaler is applied to standardize the feature values before training the model.

4. Train the Model

A K-Nearest Neighbors (KNN) classifier with K=5 is trained using the training dataset.

5. Evaluate the Model

The model performance is evaluated using:

- Accuracy Score
- Classification Report
- Confusion Matrix

6. Make Predictions

The trained model predicts the species of a new flower based on its measurements.

Project Structure

Project2/
├── iris_classification.py
├── README.md
└── requirements.txt

Installation

Install the required library:

pip install scikit-learn

Run the Project

python iris_classification.py

Sample Output

Dataset Shape: (150, 4)
Number of Samples: 150
Number of Features: 4
Number of Classes: 3

Accuracy: 100.00%

Predicted Class: setosa

Learning Outcomes

- Supervised Machine Learning
- Classification Algorithms
- Data Preprocessing
- Feature Scaling
- Model Evaluation
- Prediction using AI Models

Conclusion

This project demonstrates the implementation of a machine learning classification model using the K-Nearest Neighbors algorithm. The model successfully classifies iris flowers and provides an introduction to supervised learning concepts in Artificial Intelligence.

Author

Developed as part of the DecodeLabs AI Internship Program.