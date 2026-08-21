from djitellopy import Tello
import time

class Drone:
    def __init__(self):
        self.tello = Tello()

    def connect(self):
        self.tello.connect()

    def streamon(self):
        self.tello.streamon()
        self.frame_read = self.tello.get_frame_read()

    def streamoff(self):
        self.tello.streamoff()

    def get_frame(self):
        return self.frame_read.frame

    def takeoff(self):
        self.tello.takeoff()

    def land(self):
        self.tello.land()

    def end(self):
        self.tello.end()

    def get_telemetry(self):
        telemetry = {
            'Time': time.time(),
            'FlightTime': self.tello.get_flight_time(),
            'Battery': self.tello.get_battery(),
            'Speed': (self.tello.get_speed_x(),self.tello.get_speed_y(),self.tello.get_speed_z()),
            'Acceleration': (self.tello.get_acceleration_x(),self.tello.get_acceleration_y(),self.tello.get_acceleration_z()),
            'Orientation': (self.tello.get_roll(),self.tello.get_pitch(),self.tello.get_yaw()),
            'Temp': self.tello.get_temperature(),
            'TempH': self.tello.get_highest_temperature(),
            'TempL': self.tello.get_lowest_temperature(),
            }
        return telemetry

    def keep_alive(self):
        self.tello.send_keepalive()

    def inplace(self):
        self.tello.send_rc_control(0,0,0,0)

    
    def control(self, lrv, fbv, udv, yv):
        # lrv = left/right velocity -100 to 100
        # fbv = forward/backward velocity -100 to 100
        # udv = up/down velocity -100 to 100
        # yv = yaw velocity -100 to 100
        self.tello.send_rc_control(lrv,fbv,udv,yv)

    def stop(self):
        self.tello.emergency()