import cv2

detector = cv2.FaceDetectorYN.create("face_detection_yunet_2023mar.onnx", "", (320, 320))
total = 0
seen = 0

cam = cv2.VideoCapture(0)

while True:
    ok, frame = cam.read()
    if not ok:
        print("Cannot read the camera")
        break
    frame = cv2.flip(frame, 1)

    detector.setInputSize((frame.shape[1], frame.shape[0]))
    _, faces = detector.detect(frame)
    found = faces is not None
    if found:
        x, y, w, h = faces[0][:4].astype(int)
        centre_x = x + w // 2
        cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 3)

    width = frame.shape[1]
    if not found:
        command = "SEARCH"
    elif w > width * 0.5:
        command = "STOP"
    elif centre_x < width * 0.4:
        command = "LEFT"
    elif centre_x > width * 0.6:
        command = "RIGHT"
    else:
        command = "FORWARD"
    cv2.putText(frame, command, (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 255, 0), 3)

    total = total + 1
    if found:
        seen = seen + 1
    if total == 200:
        print("Found it in", round(100 * seen / total), "% of frames")
        total = 0
        seen = 0

    cv2.imshow("robot eye", frame)
    if cv2.waitKey(1) == ord("q"):
        break

cam.release()
cv2.destroyAllWindows()