from djitellopy import Tello 
import pandas as pd
class Logger:
    def __init__(self, tello, flight_name):
        self.tello = tello
        self.entries = list()
        self.flight_name = flight_name
    def log(self, data):
        # entry = dict({   PLACEHOLDER FOR DATA DICT
        #     'Timestamp': time,
        #     'FlightTime': tello.get_flight_time(),
        #     'Battery': tello.get_battery(),
        #     'Speed': (tello.get_speed_x(),tello.get_speed_y(),tello.get_speed_z()),
        #     'Acceleration': (tello.get_acceleration_x(),tello.get_acceleration_y(),tello.get_acceleration_z()),
        #     'Orientation': (tello.get_roll(),tello.get_pitch(),tello.get_yaw()),
        #     'Temp': tello.get_temperature(),
        #     'TempH': tello.get_highest_temperature(),
        #     'TempL': tello.get_lowest_temperature(),
        #     'Control': (None,None,None,None), # TODO
        #     'Pose': (None, None, None) # TODO
        #     'TagDetected': None # Todo,
        #     'TagID': None # TODO,
        #     'TagCenter': (None,None) # TODO,
        #     'FPS': None # TODO,
        #     'DetectionTime': None # TODO,
        #     'Loop': None # TODO
        # })

        self.entries.append(data)


    def save(self):
        df = pd.DataFrame(self.entries, index_col = 'Timestamp')
        df.to_csv(f'{self.flight_name}.csv')