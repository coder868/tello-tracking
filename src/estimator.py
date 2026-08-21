

import numpy as np
from filterpy.kalman import KalmanFilter


def make_estimator(dt=1 / 30, process_var=5.0, measurement_var=10.0):
   
    kf = KalmanFilter(dim_x=4, dim_z=2)

    # State: [x, y, vx, vy]
    kf.x = np.array([0., 0., 0., 0.])

    # Constant-velocity motion model
    kf.F = np.array([
        [1, 0, dt, 0],
        [0, 1, 0, dt],
        [0, 0, 1, 0],
        [0, 0, 0, 1],
    ])

    # We only measure position, not velocity
    kf.H = np.array([
        [1, 0, 0, 0],
        [0, 1, 0, 0],
    ])

    kf.P *= 500.0                       # initial uncertainty
    kf.R = np.eye(2) * measurement_var  # measurement noise
    kf.Q = np.eye(4) * process_var      # process noise

    return kf


def estimate(kf, detection, dt):
    
    kf.predict()

    used_measurement = False
    if detection is None:
        detections = []
    else:
        detections = [detection]

    for det in detections:
        if det.tag_id == 1: # TODO only use tag 1
            kf.update(np.array(det.center))
            used_measurement = True
            break

    x, y, vx, vy = kf.x
    return {
        'EstX': float(x),
        'EstY': float(y),
        'EstVx': float(vx),
        'EstVy': float(vy),
        'UsedMeasurement': used_measurement,
    }


def reset(kf, x, y):
    # Reset base pose of the filter position after a long occlusion or re-acquire.
    kf.x = np.array([x, y, 0., 0.])