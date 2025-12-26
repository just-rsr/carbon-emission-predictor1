
# Carbon Emission Predictor

A web application that predicts CO2 emissions from vehicles using machine learning. This project uses Flask for the web interface and scikit-learn for the ML model to help users understand their vehicle's environmental impact.

## Features

- Interactive web interface for CO2 emission prediction
- Machine learning model trained on vehicle data
- Support for various vehicle manufacturers, fuel types, and specifications
- Responsive design with Bootstrap
- Image carousel showcasing environmental awareness

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Setup Instructions

1. Clone the repository:
```bash
git clone https://github.com/just-rsr/Carbon-Emission-Predictor.git
cd Carbon-Emission-Predictor
```

2. Create a virtual environment:
```bash
python -m venv venv
```

3. Activate the virtual environment:
```bash
# On Windows
.\venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Set environment variables (Windows PowerShell):
```bash
$env:PYTHONDONTWRITEBYTECODE=1
$env:FLASK_APP="app"
$env:FLASK_ENV="development"
```

6. Run the application:
```bash
flask run
```

The application will be available at `http://localhost:5000`

## Usage

1. Navigate to the home page
2. Scroll to the "Calculations" section
3. Fill in the vehicle details:
   - Manufacturer
   - Transmission type
   - Vehicle type (Automatic/Manual)
   - Fuel type
   - Power train
   - Engine power (PS)
4. Click "Calculate" to get the CO2 emission prediction

## Project Structure

```
Carbon-Emission-Predictor/
├── app.py                 # Main Flask application
├── controllers/           # Application controllers
│   ├── __init__.py
│   └── websiterun.py     # Routes and prediction logic
├── templates/            # HTML templates
│   └── home.html
├── static/              # Static files (CSS, JS, images)
├── model.pkl           # Trained ML model
├── vehicledata.csv     # Training dataset
├── MLproject.ipynb     # Jupyter notebook for model development
├── requirements.txt    # Python dependencies
└── README.md          # Project documentation
```



## Model Information

The machine learning model is trained on vehicle data including:
- Vehicle manufacturer
- Transmission type
- Fuel type
- Engine specifications
- Power train information

The model predicts CO2 emissions in mg/km based on these input parameters.

## Technologies Used

- **Backend**: Flask (Python web framework)
- **Frontend**: HTML5, CSS3, Bootstrap 5, JavaScript
- **Machine Learning**: scikit-learn, pandas, numpy
- **Data Visualization**: matplotlib

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-feature`)
3. Commit your changes (`git commit -am 'Add new feature'`)
4. Push to the branch (`git push origin feature/new-feature`)
5. Create a Pull Request

## License

This project is open source and available under the [MIT License](LICENSE).

## Team

- **Milind Saini** - Developer
- **Ranit Srivastava** - Developer  
- **Ishita Kanaujia** - Developer
- **Aishwarya Gupta** - Developer
- **Shreya Verma** - Developer