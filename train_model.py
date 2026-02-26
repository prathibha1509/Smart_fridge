import numpy as np
import tensorflow as tf
from tensorflow.keras import layers, models, Input

# --- FIX 1: LOAD THE CORRECT SEPARATE FILES ---
X_train = np.load('X_train.npy')
y_days_train = np.load('y_days_train.npy')    # Regression labels (e.g., 17, 12, 5)
y_class_train = np.load('y_class_train.npy')  # Classification labels (e.g., 0, 1, 2, 3)

def build_multi_output_model(num_classes):
    inputs = Input(shape=(224, 224, 3))

    x = layers.Conv2D(32, (3, 3), activation='relu')(inputs)
    x = layers.MaxPooling2D((2, 2))(x)
    x = layers.Conv2D(64, (3, 3), activation='relu')(x)
    x = layers.MaxPooling2D((2, 2))(x)
    x = layers.Flatten()(x)
    x = layers.Dense(128, activation='relu')(x)

    # Output 1: Regression (Shelf Life)
    days_out = layers.Dense(1, activation='linear', name='days_output')(x)

    # Output 2: Classification (Item Type)
    class_out = layers.Dense(num_classes, activation='softmax', name='class_output')(x)

    model = models.Model(inputs=inputs, outputs=[days_out, class_out])

    model.compile(
        optimizer='adam',
        loss={
            'days_output': 'mse', 
            'class_output': 'sparse_categorical_crossentropy'
        },
        metrics={
            'days_output': 'mae', 
            'class_output': 'accuracy'
        }
    )
    return model

model = build_multi_output_model(num_classes=4)

# --- FIX 2: MAP THE CORRECT VARIABLES TO THE OUTPUT NAMES ---
model.fit(
    X_train,
    {
        'days_output': y_days_train, 
        'class_output': y_class_train
    },
    epochs=15,
    batch_size=32,
    validation_split=0.2
)

model.save('fridge_model_v2.h5')
print("Multi-output model saved.")