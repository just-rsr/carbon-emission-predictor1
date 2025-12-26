from app import app
from flask import render_template, request
import numpy as np
import pickle
import os

# Load model with proper path handling
model_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'model.pkl')
model = pickle.load(open(model_path, 'rb'))
@app.route('/')
def home():
    return render_template('home.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get form data with validation
        d1 = float(request.form.get('a', 0))  # Manufacturer
        d2 = float(request.form.get('b', 0))  # Transmission
        d3 = float(request.form.get('c', 0))  # Vehicle_Type
        d4 = float(request.form.get('d', 0))  # Fuel_Type
        d5 = float(request.form.get('e', 0))  # Powertrain
        d6 = float(request.form.get('f', 0))  # Engine_PowerPS
        
        # Create array for prediction
        arr = np.array([[d1, d2, d3, d4, d5, d6]])
        pred = model.predict(arr)
        output = pred[0]
        
        return render_template('home.html', 
                             prediction_text=f"Carbon Emissions: {output:.2f} mg/km")
    except Exception as e:
        return render_template('home.html', 
                             prediction_text="Error in prediction. Please check your inputs.")


if __name__ == '__main__':
    app.run(debug=True)

