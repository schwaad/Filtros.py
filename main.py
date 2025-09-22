import cv2
import numpy as np


def nothing(x):
    pass


# Inicia a captura da webcam
cam = cv2.VideoCapture(0)

# Obtém as dimensões do vídeo
frame_width = int(cam.get(cv2.CAP_PROP_FRAME_WIDTH))
frame_height = int(cam.get(cv2.CAP_PROP_FRAME_HEIGHT))

# Cria a janela e as trackbars
cv2.namedWindow("Camera")
cv2.createTrackbar("Vermelho", "Camera", 0, 255, nothing)
cv2.createTrackbar("Verde", "Camera", 0, 255, nothing)
cv2.createTrackbar("Azul", "Camera", 0, 255, nothing)
cv2.createTrackbar("Canny", "Camera", 0, 1, nothing)

while True:
    ret, frame = cam.read()
    if not ret:
        break

    r_alpha = cv2.getTrackbarPos("Vermelho", "Camera") / 255.0
    g_alpha = cv2.getTrackbarPos("Verde", "Camera") / 255.0
    b_alpha = cv2.getTrackbarPos("Azul", "Camera") / 255.0

    red_overlay = np.zeros_like(frame)
    green_overlay = np.zeros_like(frame)
    blue_overlay = np.zeros_like(frame)

    red_overlay[:, :] = (0, 0, 255)
    green_overlay[:, :] = (0, 255, 0)
    blue_overlay[:, :] = (255, 0, 0)

    blended_frame = frame

    if r_alpha > 0:
        blended_frame = cv2.addWeighted(blended_frame, 1, red_overlay, r_alpha, 0)

    if g_alpha > 0:
        blended_frame = cv2.addWeighted(blended_frame, 1, green_overlay, g_alpha, 0)

    if b_alpha > 0:
        blended_frame = cv2.addWeighted(blended_frame, 1, blue_overlay, b_alpha, 0)

    cv2.putText(
        blended_frame,
        "Aperte Q para sair",
        (180, 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 255, 255),
        2,
    )

    canny_trigger = cv2.getTrackbarPos("Canny", "Camera")
    if canny_trigger == 1:
        blended_frame = cv2.Canny(blended_frame, 100, 200)

    cv2.imshow("Camera", blended_frame)

    if cv2.waitKey(1) == ord("q"):
        break

cam.release()
cv2.destroyAllWindows()
