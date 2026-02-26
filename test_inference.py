import tensorflow as tf
import numpy as np
from tensorflow.keras.preprocessing.image import load_img, img_to_array

# 1. Load the trained model
model = tf.keras.models.load_model('fridge_model.h5', compile=False)
def predict_shelf_life(image_path):
    # 2. Preprocess the input image exactly like the training data
    img = load_img(image_path, target_size=(224, 224))
    img_array = img_to_array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0) # Add batch dimension

    # 3. Predict
    prediction = model.predict(img_array)
    days = max(0, round(prediction[0][0], 1)) # Round to 1 decimal, no negatives
    
    print(f"--- Virtual Fridge Analysis ---")
    print(f"Estimated Days Remaining: {days} days")
    
    if days < 2:
        print("ALERT: Consume immediately to minimize waste!")
    elif days < 5:
        print("Status: Ripening soon.")
    else:
        print("Status: Fresh.")

# Test it!
predict_shelf_life('image.png')