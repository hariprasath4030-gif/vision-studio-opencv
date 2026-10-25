import cv2

vs = cv2.VideoCapture(0)

while True:
    success, img = vs.read()
    if not success:
        print("Cannot read camera frame!")
        break
    cv2.imshow("VideoStream", img)
    key = cv2.waitKey(1) & 0xFF
    if key == ord("q"):
        break

vs.release()
cv2.destroyAllWindows()
