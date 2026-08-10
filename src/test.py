from djitellopy import Tello
import time,cv2

tello = Tello()

tello.connect()
print('connected')
print(f'Battery:{tello.get_battery()}')



# while True:
#     state = tello.get_current_state()
#     print(f'templ:{state.get('templ')}')
#     print(f'temph:{state.get('temph')}')
#     print(f'battery:{state.get('bat')}')
#     print(f'voltage:{state.get('batv')}')
#     time.sleep(1)

tello.streamon()
time.sleep(2)
tello.takeoff()
frame_read = tello.get_frame_read()

while True:
    frame = frame_read.frame
    frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
    cv2.imshow('Tello feed', frame)

    if (cv2.waitKey(1) & 0xFF) == ord('q'):
        break
    if time.time() - last_keepalive > 5:
        tello.send_command_without_return("command")
        last_keepalive = time.time()
    


tello.land()
tello.streamoff()
tello.end()
cv2.destroyAllWindows()