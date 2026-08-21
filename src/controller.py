
import numpy as np


def compute_control(target_xy=None, frame_center=None, kp=(0.3, 0.3), max_speed=30):

    if target_xy==None and frame_center==None:
        return reactive_fallback()
    
    tx, ty = target_xy
    cx, cy = frame_center

    err_x = tx - cx   # positive = target is right of center
    err_y = ty - cy   # positive = target is below center

    kp_x, kp_y = kp
    left_right = np.clip(kp_x * err_x, -max_speed, max_speed)
    up_down = np.clip(-kp_y * err_y, -max_speed, max_speed)  # image y is flipped vs. drone up

    return {
        'left_right': int(left_right),
        'forward_back': 0,
        'up_down': int(up_down),
        'yaw': 0,
    }


def reactive_fallback(mode='freeze', yaw_speed=15):
   
    if mode == 'search':
        return {'left_right': 0, 'forward_back': 0, 'up_down': 0, 'yaw': yaw_speed}
    return {'left_right': 0, 'forward_back': 0, 'up_down': 0, 'yaw': 0}