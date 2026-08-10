from pupil_apriltags import Detector
import cv2

# Tello's approximate intrinsics (960x720 stream) — better to calibrate properly if precision matters
fx, fy = 920.0, 920.0       # focal length in pixels (approximate)
cx, cy = 480.0, 360.0       # image center (half of 960x720)


tag_size = 0.16             # size of your printed tag in METERS (edge length, not including white border)

class AprilTagDetector:

    # TODO: change family to tag36h11
    def __init__(self, family="tagStandard41h12", tag_size=0.2,
                 fx=920.0, fy=920.0, cx=480.0, cy=360.0):
        self.tag_size = tag_size
        self.camera_params = [fx, fy, cx, cy]
        self._detector = Detector(families=family)

    def detect(self, frame_rgb):
        """Takes BGR frame, returns list of detections. No memory of past results."""
        gray = cv2.cvtColor(frame_rgb, cv2.COLOR_RGB2GRAY)
        return self._detector.detect(
            gray, estimate_tag_pose=True,
            camera_params=self.camera_params, tag_size=self.tag_size
        )