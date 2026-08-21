from djitellopy import Tello
import time,cv2

tello = Tello()

tello.connect()
print('connected')
print(f'Battery:{tello.get_battery()}')


tello.streamon()
time.sleep(2)
tello.takeoff()
frame_read = tello.get_frame_read()

try:
    while True:
        frame = frame_read.frame
        frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
        cv2.imshow('Tello feed', frame)

        if (cv2.waitKey(1) & 0xFF) == ord('q'):
            break

        tello.send_control_command(0,0,0,0)
        time.sleep(0.1)
    
finally:

    tello.land()
    tello.streamoff()
    tello.end()
    cv2.destroyAllWindows()

tello.land()
tello.streamoff()
tello.end()
cv2.destroyAllWindows()