
import cv2

# Inicializa a webcam
camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("Erro: Não foi possível acessar a webcam.")
    exit()

print("Webcam iniciada!")
print("Pressione Q para encerrar.")

while True:
    ret, frame = camera.read()

    if not ret:
        print("Erro ao capturar imagem.")
        break

    # Espelha a imagem
    frame = cv2.flip(frame, 1)

    # Exibe a imagem
    cv2.imshow("Classificador de Parafusos", frame)

    # Encerra ao pressionar Q
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()
