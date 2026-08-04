from djitellopy import Tello
import time

tello = Tello()

tello.connect()

while True:
    print(f'\rBattery is {tello.get_battery()}%',end="",flush=True)
    time.sleep(0.01)

# tello.takeoff()
# tello.land()