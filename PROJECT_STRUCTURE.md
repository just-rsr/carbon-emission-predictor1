# Project Structure

## Overview
This is a Flask web application that predicts CO2 emissions from vehicles using a machine learning model.

## Directory Structure
```
Carbon-Emission-Predictor/
├── app.py                    # Main Flask application entry point
├── requirements.txt          # Python dependencies
├── .gitignore               # Git ignore rules
├── README.md                # Project documentation
├── DEPLOYMENT.md            # Deployment instructions
├── PROJECT_STRUCTURE.md     # This file
├── test_model.py           # Model testing script
├── model.pkl               # Trained ML model (pickle file)
├── vehicledata.csv         # Training dataset
├── MLproject.ipynb         # Jupyter notebook for model development
│
├── controllers/            # Application logic
│   ├── __init__.py        # Package initialization
│   └── websiterun.py      # Routes and prediction logic
│
├── templates/             # HTML templates
│   └── home.html         # Main page template
│
└── static/               # Static assets
    ├── styles.css        # Main stylesheet
    ├── slider.js         # JavaScript for image carousel
    ├── image1.jpeg       # Carousel images
    ├── image2.jpeg
    ├── image3.jpeg
    ├── image4.jpeg
    ├── test1.jpg         # Team member photos
    ├── test2.jpg
    ├── test3.jpg
    └── test4.jpg
```

## Key Components

### Flask Application (app.py)
- Main entry point
- Imports controllers
- Basic Flask app configuration

### Controllers (controllers/)
- **__init__.py**: Dynamic module loading
- **websiterun.py**: Main application routes and ML prediction logic

### Templates (templates/)
- **home.html**: Single-page application with sections for:
  - Image carousel
  - Mission/Vision
  - CO2 prediction form
  - About team

### Static Assets (static/)
- CSS styling with Bootstrap integration
- JavaScript for interactive carousel
- Images for UI and team photos

### Machine Learning
- **model.pkl**: Trained scikit-learn model
- **vehicledata.csv**: Training dataset
- **MLproject.ipynb**: Model development notebook

## Features Implemented
1. ✅ Vehicle CO2 emission prediction
2. ✅ Interactive web interface
3. ✅ Responsive design
4. ✅ Image carousel
5. ✅ Form validation
6. ✅ Error handling
7. ✅ Team information section

## Technical Stack
- **Backend**: Flask, Python
- **Frontend**: HTML5, CSS3, Bootstrap 5, JavaScript
- **ML**: scikit-learn, pandas, numpy
- **Data**: CSV dataset with vehicle specifications