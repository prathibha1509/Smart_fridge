import os
import numpy as np
from tensorflow.keras.preprocessing.image import load_img, img_to_array
from sklearn.model_selection import train_test_split

# Mapping to unique classes and average days
CLASSES = ['apple', 'banana', 'carrot', 'tomato']
SHELF_LIFE_MAP = {
    'Apple(1-5)': 3, 'Apple(5-10)': 7, 'Apple(10-14)': 12,
    'Banana(1-5)': 3, 'Banana(5-10)': 7, 'Banana(10-15)': 12, 'Banana(15-20)': 17,
    'Carrot(1-2)': 1, 'Carrot(3-4)': 3, 'carrot(5-6)': 5,
    'Tomato(1-5)': 3, 'Tomato(5-10)': 7, 'Tomato(10-15)': 12,
    'Expired': 0
}

def create_dataset(data_path, img_size=(224, 224)):
    images, labels_days, labels_class = [], [], []
    
    for folder in os.listdir(data_path):
        folder_lower = folder.lower()
        # Find the base class (e.g., 'apple')
        class_id = next((i for i, c in enumerate(CLASSES) if c in folder_lower), -1)
        
        if folder in SHELF_LIFE_MAP and class_id != -1:
            days = SHELF_LIFE_MAP[folder]
            folder_path = os.path.join(data_path, folder)
            
            for img_file in os.listdir(folder_path):
                try:
                    img = load_img(os.path.join(folder_path, img_file), target_size=img_size)
                    images.append(img_to_array(img) / 255.0)
                    labels_days.append(float(days))
                    labels_class.append(class_id)
                except:
                    continue 

    return np.array(images), np.array(labels_days), np.array(labels_class)

if __name__ == "__main__":
    DATA_DIR = 'D:\\smart_fridge\\archive' # Use 'r' to avoid path errors
    X, y_days, y_class = create_dataset(DATA_DIR)
    
    # Split data
    indices = np.arange(X.shape[0])
    np.random.shuffle(indices)
    X, y_days, y_class = X[indices], y_days[indices], y_class[indices]
    
    split = int(0.8 * len(X))
    np.save('X_train.npy', X[:split]); np.save('X_test.npy', X[split:])
    np.save('y_days_train.npy', y_days[:split]); np.save('y_days_test.npy', y_days[split:])
    np.save('y_class_train.npy', y_class[:split]); np.save('y_class_test.npy', y_class[split:])
    print(f"Dataset ready with {len(X)} images across {len(CLASSES)} classes.")