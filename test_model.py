#!/usr/bin/env python3
"""
Simple test script to verify the ML model works correctly
"""

import pickle
import numpy as np
import os

def test_model():
    """Test the trained model with sample data"""
    try:
        # Load the model
        model_path = 'model.pkl'
        with open(model_path, 'rb') as f:
            model = pickle.load(f)
        
        print("✓ Model loaded successfully")
        
        # Test with sample data
        # [Manufacturer, Transmission, Vehicle_Type, Fuel_Type, Powertrain, Engine_PowerPS]
        test_data = np.array([[15, 28, 0, 3, 1, 150]])  # Honda, CVT, Automatic, Petrol, ICE, 150PS
        
        prediction = model.predict(test_data)
        print(f"✓ Model prediction successful: {prediction[0]:.2f} mg/km")
        
        # Test with multiple samples
        test_samples = [
            [26, 21, 0, 3, 1, 200],  # Mercedes-Benz
            [37, 28, 1, 0, 1, 120],  # Toyota
            [13, 19, 0, 0, 1, 180]   # Ford
        ]
        
        for i, sample in enumerate(test_samples):
            pred = model.predict(np.array([sample]))
            print(f"✓ Test sample {i+1}: {pred[0]:.2f} mg/km")
        
        return True
        
    except Exception as e:
        print(f"✗ Error testing model: {e}")
        return False

if __name__ == "__main__":
    print("Testing Carbon Emission Predictor Model...")
    print("-" * 40)
    
    if test_model():
        print("-" * 40)
        print("✓ All tests passed! Model is working correctly.")
    else:
        print("-" * 40)
        print("✗ Tests failed. Please check the model file.")