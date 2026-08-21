from connect import Drone
from detector import AprilTagDetector
from estimator import make_estimator, estimate
from controller import compute_control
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
loop_start_time = time.perf_counter()
last_frame_time = time.monotonic()
loop_duration = 0.0333

try:

    while True:
        
        # Tello frame
        frame = drone.get_frame()
        frame_time = time.monotonic()
        frame_dt = frame_time-last_frame_time
        last_frame_time = frame_time
        if frame is None:
            continue

        # AprilTag detection
        detection_start = time.perf_counter()
        detections = atd.detect(frame)
        detection_time = time.perf_counter() - detection_start

        # Kalman filter estimation
        estimation_start_time = time.perf_counter()
        # estimate_result = estimate(
        #     kf,
        #     detections,
        #     frame_dt
        # )
        estimation_time = time.perf_counter() - estimation_start_time

        # Drone control
        control_start = time.perf_counter()
        # controls = compute_control()
        # drone.control(controls)
        control_time = time.perf_counter() - control_start

        # Log telemetry    
        flight_telem = drone.get_telemetry()
        logger.log(
            datetime.now().isoformat(timespec='milliseconds'),
            flight_telem,
            detections,
            frame_dt,
            detection_time,
            estimation_time,
            loop_duration
        )

        # Draw detection and telemetry annotations
        if detections is None:
            detections = []

        id_string = ''

        for det in detections:
            id_string+= str(det.tag_id) + ', '
            corners = det.corners.astype(int)

            cv2.polylines(
                frame,
                [corners],
                True,
                (0,255,0),
                2
            )

            # Text for tag ID in corner
            x,y = corners[0]
            cv2.putText(
                frame,
                f"ID: {det.tag_id}",
                (x,y-10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0,255,0),
                2
            )

        if len(id_string)>0:
            id_string = id_string[:-2]
        else:
            id_string = 'NONE'


        lines = [
            f"Flight time : {flight_telem['FlightTime']}",
            f"Battery     : {flight_telem['Battery']}%",
            f"Temp        : {flight_telem['Temp']} C",
            'Tag ID       : ' + id_string,
            f"Loop        : {1/max(1e-6,loop_duration)} Hz",
            f"Frame       : {1/max(1e-6,frame_dt)} Hz"
        ]

        frame_height, frame_width = frame.shape[:2]

        x = frame_width - 200
        y = frame_height - 100

        for line in lines:
            cv2.putText(
                frame,
                line,
                (x, y),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (255, 255, 255),
                2
            )

            y += 25

        cv2.imshow('Tello', cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)) 
    
        # Keep alive
        if time.monotonic()-last_keepalive >0.1:
            drone.inplace()
            last_keepalive = time.monotonic()

        # End flight
        if (cv2.waitKey(1) & 0xFF) == ord('q'):
            break

        # Loop duration tracking
        loop_end_time = time.perf_counter()
        loop_duration = loop_end_time-loop_start_time
        loop_start_time = loop_end_time

finally:

    drone.land()
    drone.streamoff()
    drone.end()
    logger.save()
    cv2.destroyAllWindows()