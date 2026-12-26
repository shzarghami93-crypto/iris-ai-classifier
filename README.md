# Iris Flower Classification

## About

This project was developed for educational purposes to demonstrate how
machine learning can classify flowers based on their physical
characteristics.

An educational machine learning project that uses supervised multiclass
classification to identify the species of an Iris flower based on its
measurements. The application includes a graphical user interface built
with Python and Tkinter.

## Application Screenshot

<figure>
<img src="app%20screen.png" alt="Application screenshot" />
<figcaption aria-hidden="true">Application screenshot</figcaption>
</figure>

## Flower Species

- Iris Setosa
- Iris Versicolor
- Iris Virginica

## Input Features

| Feature      | Description         |
|--------------|---------------------|
| Sepal Length | Length of the sepal |
| Sepal Width  | Width of the sepal  |
| Petal Length | Length of the petal |
| Petal Width  | Width of the petal  |

All measurements are in centimeters (cm).

## How It Works

1.  Load the Iris dataset.
2.  Split the data into training and testing sets.
3.  Train a classification model using the training data.
4.  Evaluate the model using the testing data.
5.  Enter the four flower measurements in the graphical interface.
6.  Predict the most likely flower species.

## Model Evaluation Results

The model achieved an overall accuracy of **97%** on the test set (30 samples).

### Classification Report

![Classification Report](accuracy.jpeg)

| Species      | Precision | Recall | F1-Score | Support |
|--------------|-----------|--------|----------|---------|
| setosa       | 1.00      | 1.00   | 1.00     | 13      |
| versicolor   | 1.00      | 0.89   | 0.94     | 9       |
| virginica    | 0.89      | 1.00   | 0.94     | 8       |
| **accuracy** |           |        | **0.97** | **30**  |
| macro avg    | 0.96      | 0.96   | 0.96     | 30      |
| weighted avg | 0.97      | 0.97   | 0.97     | 30      |

### Confusion Matrix

![Confusion Matrix](matrix.png)

## Features

- Multiclass flower classification
- Graphical user interface
- Model training and testing
- Accuracy and precision evaluation
- Confusion matrix visualization

## Technologies

- Python
- Tkinter
- Pandas
- Scikit-learn
- Matplotlib
- OpenPyXL

## Installation

Install the required libraries:

``` bash
pip install pandas scikit-learn matplotlib openpyxl