
import cv2
import imutils

# Initialize camera
cam = cv2.VideoCapture(0)

if not cam.isOpened():
    print("Camera not detected!")
    exit()

while True:
    ret, img = cam.read()

    # Check whether frame is captured
    if not ret or img is None:
        print("Cannot read camera frame!")
        break

    # Resize image
    img = imutils.resize(img, width=1000)

    # Display camera
    cv2.imshow("Camera Test", img)

    # Press Q to exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()
