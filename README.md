# StudentIQ

Intelligent Academic Performance Prediction System

## Overview

StudentIQ is a Streamlit-based machine learning
application for estimating final academic grades
and demonstrating academic risk identification.

## Features

- Early prediction using 9 input features
- Later prediction using 11 input features
- Automatic input validation
- Reusable feature engineering
- Academic risk indicators
- Optional MongoDB prediction history
- Session-specific history isolation
- CSV exports
- Model performance dashboard
- Responsive application interface

## Technology Stack

Python, Streamlit, Scikit-learn, Pandas,
NumPy, MongoDB Atlas and Joblib.

## Installation

Use the Python version recorded in .python-version.

Create a virtual environment and install:

    python -m pip install -r requirements.txt

## Database Configuration

Copy .streamlit/secrets.toml.example to:

    .streamlit/secrets.toml

Enter your MongoDB connection URI.

Alternatively, configure MONGODB_URI as an
environment variable.

Never commit actual database credentials.

Prediction functionality remains available
without a MongoDB connection.

For database-enabled deployment, initialize the
history indexes before accepting saved predictions:

    python -c "from services.database_service import initialize_indexes; initialize_indexes()"

## Run the Application

    python -m streamlit run app.py

## Application Tests

    python -m unittest discover -s tests -v

## Machine Learning Engine Tests

Change into the engine directory and run:

    python -m unittest discover -s tests -v

## Privacy

Raw student inputs are not stored in MongoDB.

Prediction storage is optional.

Saved prediction results are isolated by random
session identifiers and expire after 30 days.

The application does not provide authenticated
personal accounts.

## Dataset

UCI Student Performance Dataset, Mathematics course.

395 Portuguese secondary-school student records.

https://archive.ics.uci.edu/dataset/320/student+performance

## Limitations

The models have not been validated for Indian
schools, colleges or MCA students.

Predictions are educational estimates and should
not be used as the sole basis for academic decisions.

## Model Version

v1

## Application Version

1.0.0

## Model Training

The application uses the previously locked and
verified machine learning pipelines.

No model retraining is performed.
