import os
os.environ["TF_USE_LEGACY_KERAS"] = "1"
import cv2
import numpy as np
import tensorflow as tf
from pathlib import Path


class ClassificadorParafuso:
    def __init__(self):
        base_dir = Path(__file__).parent
        model_path = base_dir / "modelo" / "keras_model.h5"
        labels_path = base_dir / "modelo" / "labels.txt"

        # Carrega o modelo treinado
        self.model = tf.keras.models.load_model(
            model_path,
            compile=False
        )

        # Carrega os nomes das classes
        with open(labels_path, "r", encoding="utf-8") as file:
            self.labels = [
                line.strip().split(" ", 1)[-1]
                for line in file.readlines()
            ]

        # Identifica o tamanho de entrada do modelo
        input_shape = self.model.input_shape
        self.height = input_shape[1]
        self.width = input_shape[2]

        print("Modelo carregado com sucesso!")
        print("Classes:", self.labels)

    def predict(self, frame):
        # OpenCV captura imagens em BGR.
        # O modelo recebe imagens em RGB.
        image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # Redimensiona para o tamanho esperado pela CNN
        image = cv2.resize(
            image,
            (self.width, self.height)
        )

        # Normaliza os pixels para o intervalo [-1, 1]
        image = (image.astype(np.float32) / 127.5) - 1

        # Adiciona a dimensão do lote
        image = np.expand_dims(image, axis=0)

        # Realiza a classificação
        predictions = self.model.predict(
            image,
            verbose=0
        )[0]

        # Identifica a classe com maior probabilidade
        class_index = int(np.argmax(predictions))

        class_name = self.labels[class_index]
        confidence = float(predictions[class_index])

        return class_name, confidence
