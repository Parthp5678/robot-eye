import cv2
import numpy as np
MIRROR = True
VIEW = 60   # roughly how many degrees wide the camera sees	

low = np.array([100, 80, 80])
high = np.array([120, 255, 255])

def click(event, x, y, flags, param):
    global low, high
    if event == cv2.EVENT_LBUTTONDOWN:
        h = int(hsv[y, x][0])
        low = np.array([max(h - 10, 0), 80, 80])
        high = np.array([min(h + 10, 179), 255, 255])
        print("Following hue", h)

total = 0
seen = 0

cam = cv2.VideoCapture(0)
cv2.namedWindow("robot eye")
cv2.setMouseCallback("robot eye", click)

while True:
    ok, frame = cam.read()
    if not ok:
        print("Cannot read the camera")
        break
    if MIRROR:
        frame = cv2.flip(frame, 1)
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    mask = cv2.inRange(hsv, low, high)

    # find the object and draw a box
    shapes, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    found = False
    if shapes:
        biggest = max(shapes, key=cv2.contourArea)
        if cv2.contourArea(biggest) > 800:
            found = True
            x, y, w, h = cv2.boundingRect(biggest)
            centre_x = x + w // 2
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 3)
            cv2.circle(frame, (centre_x, y + h // 2), 6, (0, 0, 255), -1)

    # decide what the robot should do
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
    if found:
        height = frame.shape[0]
        centre_y = y + h // 2
        pan = int(90 + (centre_x / width - 0.5) * VIEW)
        tilt = int(90 + (centre_y / height - 0.5) * VIEW * 0.75)
        cv2.putText(frame, f"{pan},{tilt}", (20, 100), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 3)
    total = total + 1
    if found:
        seen = seen + 1
    if total == 200:
        print("Found it in", round(100 * seen / total), "% of frames")
        total = 0
        seen = 0
    cv2.imshow("robot eye", frame)
    cv2.imshow("what it cares about", mask)
    if cv2.waitKey(1) == ord("q"):
        break

cam.release()
cv2.destroyAllWindows()