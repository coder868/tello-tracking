from connect import Drone
from detector import AprilTagDetector
from controller import compute_control
from estimator import make_estimator, estimate
from logger import Logger
import cv2
import time
from datetime import datetime


drone = Drone()

atd = AprilTagDetector(
    family="tagStandard41h12",
    tag_size=0.2,
    fx=920.0,
    fy=920.0,
    cx=480.0,
    cy=360.0
)

kf = make_estimator()

logger = Logger(
    flight_name=datetime.now().isoformat(timespec='milliseconds')
)


drone.connect()

drone.streamon()
drone.takeoff()

last_keepalive = time.monotonic()

loop_start = time.perf_counter()
last_estimate_time = time.monotonic()


while True:

    # Get frame
    frame = drone.get_frame()


   # AprilTag detection
    detection_start = time.perf_counter()
    detections = atd.detect(frame)
    detection_time = time.perf_counter() - detection_start


    # Draw AprilTag detections
    for det in detections:
        corners = det.corners.astype(int)

        cv2.polylines(
            frame,
            [corners],
            True,
            (0, 255, 0),
            2
        )

        # Draw tag ID
        x, y = corners[0]
        cv2.putText(
            frame,
            f"ID: {det.tag_id}",
            (x, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0, 255, 0),
            2
        )



    # Calculate estimator dt

    now = time.monotonic()

    dt = now - last_estimate_time

    last_estimate_time = now



    # Estimation

    estimation_start = time.perf_counter()

    est = estimate(kf, detections, dt)

    estimation_time = time.perf_counter() - estimation_start



    # Control

    # controls = compute_control(est)
    # drone.control(controls)



    # Loop timing

    loop_time = time.perf_counter() - loop_start

    loop_start = time.perf_counter()



    # Logging

    logger.log(
        datetime.now().isoformat(timespec='milliseconds'),
        drone.get_telemetry(),
        detections,
        est,
        detection_time,
        estimation_time,
        loop_time
    )



    # Display frame

    cv2.imshow("Tello", frame)


    # Quit
    if (cv2.waitKey(1) & 0xFF) == ord('q'):
        break



    # Keep alive

    if time.monotonic() - last_keepalive > 5:

        drone.keep_alive()

        last_keepalive = time.monotonic()


drone.land()
drone.streamoff()
drone.end()
cv2.destroyAllWindows()