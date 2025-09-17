#!/usr/bin/env python3

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Test loading the models
print("Testing model loading...")

try:
    from app import load_models
    
    # Try to load models
    if load_models():
        print("✅ SUCCESS: Models loaded successfully!")
        print("✅ You can now run the Flask app with: python app.py")
        
        # Test a quick prediction
        from app import predict_sentiment
        test_text = "I am happy today"
        prediction, confidence, prob_dist = predict_sentiment(test_text)
        
        if prediction:
            print(f"✅ Test prediction successful:")
            print(f"   Text: '{test_text}'")
            print(f"   Prediction: {prediction}")
            print(f"   Confidence: {confidence:.3f}")
        else:
            print("❌ Test prediction failed")
            
    else:
        print("❌ FAILED: Could not load models")
        
except Exception as e:
    print(f"❌ ERROR: {str(e)}")
    import traceback
    traceback.print_exc()
