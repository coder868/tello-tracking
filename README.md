april tags - generated using https://tools.limelightvision.io/apriltag-generator

tello-tracking

drone tracks a tag and tries to keep it centered, even if it goes behind something, disappears, or leaves field of view
-------------------------------------------------------------
setup
pip install djitellopy opencv-python opencv-contrib-python filterpy numpy matplotlib pupil-apriltags

connect laptop to the tello's wifi first
---------------------------
how to run:

python src/main.py
-------------------------------------------------
how it works (roughly)

connect.py - talks to the drone (only file that touches djitellopy directly)
detector.py - finds the apriltag in the camera frame
estimator.py - kalman filter, keeps guessing where the target is even when detector loses it
controller.py - turns pixel error into drone movement commands (basic P controller rn)
logger.py - dumps everything to csv for later
main.py - runs the actual loop
-----------------------------------
status
 connect + video stream working (done)
 tag detection working (done)
 basic P controller centers on a still tag (done)
 logging setup (done)
 moving target tracking (done)
 kalman filter wired in
 occlusion testing (reactive vs predictive comparison)
 writeup + plots

todo / ideas
video generator that has a moving apriltag
    use tv instead of physically moving april tag
    simulate depth tracking by modulating apriltag size
tune Kp, probably too aggressive rn
try with other types of kalman filter (ekf, ukf)
add PID maybe if P alone oscillates too much
test with actual moving target not just me waving the tag around
occlusion test setup (cardboard panel timing)

more soon