import os
import pandas as pd
import numpy as np
import joblib
import matplotlib.pyplot as plt
from itertools import cycle
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.metrics import roc_curve, auc
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense
from tensorflow.keras.optimizers import SGD

def train_and_save():
    base_path = os.path.dirname(__file__)
    csv_path = os.path.join(base_path, "..", "data", "dataset_anemia.csv")
    
    if not os.path.exists(csv_path):
        print(f"Error: No se encuentra {csv_path}")
        return

    df = pd.read_csv(csv_path)
    X = df.drop('clase', axis=1)
    y = df['clase']

    # 1. Preprocesamiento
    categorical_cols = X.columns.tolist()
    preprocessor = ColumnTransformer(
        transformers=[('cat', OneHotEncoder(handle_unknown='ignore', sparse_output=False), categorical_cols)]
    )
    X_encoded = preprocessor.fit_transform(X)
    
    encoder_y = OneHotEncoder(sparse_output=False)
    y_encoded = encoder_y.fit_transform(y.values.reshape(-1, 1))

    # 2. División para Evaluación
    X_train, X_test, y_train, y_test = train_test_split(X_encoded, y_encoded, test_size=0.2, random_state=42)

    # 3. Modelo
    model = Sequential([
        Dense(32, input_dim=X_train.shape[1], activation="relu"),
        Dense(16, activation="relu"),
        Dense(y_encoded.shape[1], activation="softmax")
    ])
    model.compile(optimizer=SGD(learning_rate=0.01), loss="categorical_crossentropy", metrics=["accuracy"])
    
    # 4. Entrenamiento (Guardando el historial)
    print("Entrenando y generando métricas...")
    history = model.fit(X_train, y_train, validation_data=(X_test, y_test), epochs=100, verbose=0, batch_size=16)
    
    # 5. Guardar Archivos
    model.save(os.path.join(base_path, "model_anemia.h5"))
    joblib.dump(preprocessor, os.path.join(base_path, "preprocessor.pkl"))
    joblib.dump(encoder_y, os.path.join(base_path, "encoder_y.pkl"))

    # =========================
    # Gráficas de Rendimiento

    plt.figure(figsize=(18, 5))

    # --- Curva de Pérdida ---
    plt.subplot(1, 3, 1)
    plt.plot(history.history["loss"], label="Entrenamiento")
    plt.plot(history.history["val_loss"], label="Validación")
    plt.title("Pérdida (Loss)")
    plt.xlabel("Épocas")
    plt.legend()

    # --- Curva de Precisión ---
    plt.subplot(1, 3, 2)
    plt.plot(history.history["accuracy"], label="Entrenamiento")
    plt.plot(history.history["val_accuracy"], label="Validación")
    plt.title("Precisión (Accuracy)")
    plt.xlabel("Épocas")
    plt.legend()

    # --- Curva ROC ---
    plt.subplot(1, 3, 3)
    y_score = model.predict(X_test)
    n_classes = y_encoded.shape[1]
    fpr, tpr, roc_auc = {}, {}, {}
    colors = cycle(["aqua", "darkorange", "cornflowerblue"])

    for i, color in zip(range(n_classes), colors):
        fpr[i], tpr[i], _ = roc_curve(y_test[:, i], y_score[:, i])
        roc_auc[i] = auc(fpr[i], tpr[i])
        class_label = encoder_y.categories_[0][i]
        plt.plot(fpr[i], tpr[i], color=color, lw=2, label=f'{class_label} (AUC = {roc_auc[i]:.2f})')

    plt.plot([0, 1], [0, 1], 'k--', lw=2)
    plt.title("Curvas ROC")
    plt.legend(loc="lower right", fontsize='small')
    
    plt.tight_layout()
    plt.show()
    print("Proceso terminado. Gráficas generadas.")

if __name__ == "__main__":
    train_and_save()