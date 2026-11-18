import cv2
import time


class Camera:

    def __init__(self, camera_index=None):

        self.camera_index = camera_index
        self.cap = None
        self.window_name = "AI Fitness - Smart Connect Camera"

        self.prev_time = 0
        self.fps = 0

    # -----------------------------------------
    # 1. Detect Available Cameras
    # -----------------------------------------

    def detect_camera(self):

        print("\n[INFO] Scanning available cameras...\n")

        available_cameras = []

        for index in range(10):

            cap = cv2.VideoCapture(index, cv2.CAP_DSHOW)

            if not cap.isOpened():
                cap.release()
                continue

            success, frame = cap.read()

            if success and frame is not None:

                height, width = frame.shape[:2]

                print(
                    f"[FOUND] Camera Index: {index} | "
                    f"Resolution: {width}x{height}"
                )

                available_cameras.append(index)

            cap.release()

        return available_cameras

    # -----------------------------------------
    # 2. Initialize Camera
    # -----------------------------------------

    def start(self):

        if self.camera_index is None:

            cameras = self.detect_camera()

            if not cameras:
                raise RuntimeError(
                    "No working cameras detected!"
                )

            print("\nAvailable camera indexes:", cameras)

            # Select camera index
            self.camera_index = int(
                input("\nEnter camera index to use: ")
            )

        print(
            f"\n[INFO] Connecting to camera {self.camera_index}..."
        )

        # DirectShow backend for Windows
        self.cap = cv2.VideoCapture(
            self.camera_index,
            cv2.CAP_DSHOW
        )

        if not self.cap.isOpened():

            self.cap.release()

            raise RuntimeError(
                "Unable to connect to selected camera."
            )

        # Set resolution
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

        # Reduce capture buffer
        self.cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)

        print("[SUCCESS] Camera connected successfully!")

    # -----------------------------------------
    # 3. Capture Video Frame
    # -----------------------------------------

    def read_frame(self):

        if self.cap is None:
            return None

        success, frame = self.cap.read()

        if not success:
            return None

        # Mirror camera
        frame = cv2.flip(frame, 1)

        return frame

    # -----------------------------------------
    # 4. Calculate FPS
    # -----------------------------------------

    def calculate_fps(self):

        current_time = time.time()

        if self.prev_time != 0:

            self.fps = 1 / (
                current_time - self.prev_time
            )

        self.prev_time = current_time

        return int(self.fps)

    # -----------------------------------------
    # 5. Display Information
    # -----------------------------------------

    def draw_interface(self, frame):

        fps = self.calculate_fps()

        cv2.putText(
            frame,
            "AI FITNESS POSTURE ASSISTANT",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )

        cv2.putText(
            frame,
            f"Camera Index: {self.camera_index}",
            (20, 80),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 255, 255),
            2
        )

        cv2.putText(
            frame,
            f"FPS: {fps}",
            (20, 115),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0, 255, 255),
            2
        )

        cv2.putText(
            frame,
            "Press ESC to Exit",
            (20, frame.shape[0] - 20),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0, 0, 255),
            2
        )

        return frame

    # -----------------------------------------
    # 6. Main Camera Loop
    # -----------------------------------------

    def run(self):

        try:

            self.start()

            cv2.namedWindow(
                self.window_name,
                cv2.WINDOW_NORMAL
            )

            while True:

                frame = self.read_frame()

                if frame is None:

                    print("[ERROR] Frame capture failed.")
                    break

                frame = self.draw_interface(frame)

                cv2.imshow(
                    self.window_name,
                    frame
                )

                key = cv2.waitKey(1) & 0xFF

                # ESC to exit
                if key == 27:
                    break

        except Exception as error:

            print(f"\n[ERROR] {error}")

        finally:

            self.release()

    # -----------------------------------------
    # 7. Release Camera
    # -----------------------------------------

    def release(self):

        if self.cap is not None:

            self.cap.release()
            self.cap = None

        cv2.destroyAllWindows()

        print("\n[INFO] Camera resources released.")


# -----------------------------------------
# MAIN EXECUTION
# -----------------------------------------

if __name__ == "__main__":

    camera = Camera()

    camera.run()