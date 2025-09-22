import cv2
import numpy as np


def nothing(x):
    pass


cam = cv2.VideoCapture(0)

frame_width = int(cam.get(cv2.CAP_PROP_FRAME_WIDTH))
frame_height = int(cam.get(cv2.CAP_PROP_FRAME_HEIGHT))

cv2.namedWindow("Camera")
cv2.createTrackbar("Vermelho", "Camera", 0, 255, nothing)
cv2.createTrackbar("Verde", "Camera", 0, 255, nothing)
cv2.createTrackbar("Azul", "Camera", 0, 255, nothing)
cv2.createTrackbar("Canny", "Camera", 0, 1, nothing)
cv2.createTrackbar("Matiz", "Camera", 90, 179, nothing)
cv2.createTrackbar("Saturação", "Camera", 127, 255, nothing)


# TO-DO: Estudar como refatorar o código
def change_hue(hue_value, hue_shift):
    new_hue = (hue_value.astype(int) + hue_shift) % 180
    new_hue = new_hue.astype(np.uint8)
    return new_hue


def change_saturation(saturation_value, saturation_scale):
    new_saturation = saturation_value.astype(int) * (saturation_scale / 127.0)
    new_saturation = np.clip(new_saturation, 0, 255)
    new_saturation = new_saturation.astype(np.uint8)
    return new_saturation


while True:
    ret, frame = cam.read()
    if not ret:
        break

    # TO-DO: Estudar como refatorar o código
    hue_shift = cv2.getTrackbarPos("Matiz", "Camera") - 90
    saturation_scale = cv2.getTrackbarPos("Saturação", "Camera")
    canny_trigger = cv2.getTrackbarPos("Canny", "Camera")
    r_alpha = cv2.getTrackbarPos("Vermelho", "Camera") / 255.0
    g_alpha = cv2.getTrackbarPos("Verde", "Camera") / 255.0
    b_alpha = cv2.getTrackbarPos("Azul", "Camera") / 255.0
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    h, s, v = cv2.split(hsv)

    hsv_modificado = cv2.merge(
        [change_hue(h, hue_shift), change_saturation(s, saturation_scale), v]
    )
    frame_processado = cv2.cvtColor(hsv_modificado, cv2.COLOR_HSV2BGR)

    if canny_trigger == 1:
        canny_result = cv2.Canny(frame_processado, 100, 200)
        frame_processado = cv2.cvtColor(canny_result, cv2.COLOR_GRAY2BGR)

    blended_frame = frame_processado

    if r_alpha > 0:
        red_overlay = np.full_like(blended_frame, (0, 0, 255))
        blended_frame = cv2.addWeighted(blended_frame, 1, red_overlay, r_alpha, 0)
    if g_alpha > 0:
        green_overlay = np.full_like(blended_frame, (0, 255, 0))
        blended_frame = cv2.addWeighted(blended_frame, 1, green_overlay, g_alpha, 0)
    if b_alpha > 0:
        blue_overlay = np.full_like(blended_frame, (255, 0, 0))
        blended_frame = cv2.addWeighted(blended_frame, 1, blue_overlay, b_alpha, 0)

    cv2.putText(
        blended_frame,
        "Aperte Q para sair",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 255, 255),
        2,
    )
    cv2.imshow("Camera", blended_frame)

    if cv2.waitKey(1) == ord("q"):
        break

cam.release()
cv2.destroyAllWindows()
