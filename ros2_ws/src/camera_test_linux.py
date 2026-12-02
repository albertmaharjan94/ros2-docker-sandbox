# Camera test: shows the camera in a window. Press q to quit.
#   Linux:            python3 camera_test.py
#   Windows, macOS:   run `lab webcam` in another terminal, open http://localhost:6081, then
#                     python3 camera_test.py http://localhost:6081/stream
import sys
import cv2

cap = cv2.VideoCapture(sys.argv[1] if len(sys.argv) > 1 else 0)

if not cap.isOpened():
    print("Error: Could not open camera. Windows and macOS: see the top of this file.")
    sys.exit(1)

while True:
    ret, frame = cap.read()
    if not ret:
        print("Error: Can't receive frame. Exiting...")
        break

    cv2.imshow('Webcam Feed', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
