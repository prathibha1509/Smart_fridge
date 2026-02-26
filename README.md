SmartFridge AI:
Automated Inventory & Shelf-Life Prediction
SmartFridge AI is a computer vision platform that identifies produce and predicts its remaining shelf life. By using a Multi-Output CNN, the system can see what is in your fridge and estimate exactly how many days are left before it spoils.

Key Features:
AI Recognition: Detects apples, bananas, carrots, and tomatoes from photos.
Shelf-Life Regression: Predicts "Days Remaining" based on visual ripeness and texture.

Pro Dashboard:
A modern, glassmorphism-style interface that sorts items by urgency.

Waste Prevention:
Color-coded alerts (Red = Critical, Green = Fresh) to help you prioritize consumption.
 
Tech Stack:
AI/ML- TensorFlow, Keras (Multi-Output CNN).
Backend- Flask, Python.
Frontend- Vue.js, Axios.
IDE-VS Code.
 
The Model:
The project uses a custom neural network architecture that handles two tasks at once:

Classification: Labels the item name (e.g., "Banana").

Regression: Predicts the continuous numerical value for days remaining.

 Quick Start
1. Requirements
Bash
pip install tensorflow flask flask-cors numpy scikit-learn
2. Prepare Data & Train
Place your dataset in the archive/ folder, then run:

Bash:
python preprocess.py
python train_model.py
3. Run the App
Start Backend: python app.py

Start Frontend:

Bash
cd frontend
npm install
npm run dev

Project Structure
app.py: Flask server for AI inference.
train_model.py: Custom CNN training script.
preprocess.py: Data cleaning and label mapping.
frontend/: Vue.js dashboard source.
