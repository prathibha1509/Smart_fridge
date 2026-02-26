from flask import Flask, request, jsonify
from flask_cors import CORS
import tensorflow as tf
import numpy as np
import os
from tensorflow.keras.preprocessing.image import load_img, img_to_array

app = Flask(__name__)
CORS(app)

CLASSES = ['Apple', 'Banana', 'Carrot', 'Tomato']
model = tf.keras.models.load_model('fridge_model_v2.h5', compile=False)

@app.route('/predict', methods=['POST'])
def predict():
    if 'file' not in request.files:
        return jsonify({'error': 'No file'}), 400
    
    file = request.files['file']
    path = os.path.join('uploads', file.filename)
    file.save(path)

    # 1. Process the image and store it in the variable 'img'
    # Make sure this variable name matches what you use in model.predict()
    img = img_to_array(load_img(path, target_size=(224, 224))) / 255.0
    img = np.expand_dims(img, axis=0)

    # 2. Run the prediction
    predictions = model.predict(img)

    # 3. Handle Multi-output or Single-output indexing
    if isinstance(predictions, list):
        days_val = float(max(0, round(predictions[0].flatten()[0], 1)))
        class_idx = np.argmax(predictions[1].flatten())
        item_name = CLASSES[class_idx]
    else:
        days_val = float(max(0, round(predictions.flatten()[0], 1)))
        item_name = "Produce Item"

    # 4. Status and Color Logic
    status, color = ("Critical", "red") if days_val <= 2 else ("Warning", "orange") if days_val <= 5 else ("Healthy", "green")

    return jsonify({
        "item_name": item_name,
        "days": days_val,
        "status": status,
        "color": color
    })
if __name__ == '__main__':
    if not os.path.exists('uploads'): os.makedirs('uploads')
    app.run(debug=True, port=5000)