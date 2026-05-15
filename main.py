import cv2

from src.camera.camera_stream import CameraStream
from src.detection.face_detection import FaceDetector
from src.navigation.navigation_logic import NavigationController
from src.motor_control.serial_controller import SerialController

def main():
    camera = CameraStream()
    detector = FaceDetector()
    navigator = NavigationController()
    serial_controller = SerialController(port='COM3')
    last_command = None
    command_counter = 0
    stable_command = None

    print("[INFO] Starting vision system...")
    print("[INFO] Initializing camera stream...")
    print("[INFO] Loading face detection model...")
    print("[INFO] Press 'q' to exit")

    while True:
        frame = camera.get_frame()

        if frame is None:
            print("[WARNING] Failed to capture frame")
            break

        faces = detector.detect_faces(frame)

        frame = detector.draw_faces(frame, faces)
        command = navigator.get_navigation_command(faces)
        if command == stable_command:
            command_counter += 1
        else:
            stable_command = command
            command_counter = 1

        if command_counter == 5 and stable_command != last_command:
            print(f"[NAVIGATION] {stable_command}")

            serial_controller.send_command(stable_command)

            last_command = stable_command

        cv2.putText(
            frame,
            f"Faces Detected: {len(faces)}",
            (10, 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )
        

        cv2.imshow("Vision-Guided Robot", frame)

        key = cv2.waitKey(1)

        if key == ord('q'):
            break

    camera.release()
    serial_controller.close()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()