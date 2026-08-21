from djitellopy import Tello 
import pandas as pd
class Logger:
    def __init__(self, flight_name):
        self.entries = list()
        self.flight_name = flight_name

    
    def log(self, 
            datetime, 
            flight_telem,
            detections,
            frame_dt,
            detection_time,
            estimation_time,
            loop_duration):

        self.entries.append(loop_duration)
        # TODO


    def save(self):
        df = pd.DataFrame(self.entries)
        df.set_index('Timestamp',inplace=True)
        df.to_csv(f'{self.flight_name}.csv', )