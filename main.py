
import cv2
from classificador import ClassificadorParafuso


def main():
    # Inicializa o classificador
    classifier = ClassificadorParafuso()

    # Inicializa a webcam
    camera = cv2.VideoCapture(0)

    if not camera.isOpened():
        print("Erro: Não foi possível acessar a webcam.")
        return

    print("Classificador iniciado!")
    print("Pressione Q para encerrar.")

    while True:
        ret, frame = camera.read()

        if not ret:
            print("Erro ao capturar imagem.")
            break

        # Espelha a imagem
        frame = cv2.flip(frame, 1)

        # Realiza a classificação
        class_name, confidence = classifier.predict(frame)

        # Define o texto de resultado
        if confidence >= 0.60:
            result = class_name
            color = (0, 255, 0)
        else:
            result = "Nao reconhecido"
            color = (0, 0, 255)

        # Exibe o resultado
        cv2.putText(
            frame,
            f"Classe: {result}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.9,
            color,
            2
        )

        cv2.putText(
            frame,
            f"Confianca: {confidence * 100:.1f}%",
            (20, 80),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 255, 255),
            2
        )

        cv2.imshow("Classificador de Parafusos", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    camera.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
