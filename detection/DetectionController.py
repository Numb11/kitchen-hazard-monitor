import sys
import os
os.environ["PYTHONCOM"] = "MTA"
if sys.platform == "win32":
    sys.coinit_flags = 0
import win32com
from bleak.backends.winrt.util import allow_sta
    # tell Bleak we are using a graphical user interface that has been properly
    # configured to work with asyncio
allow_sta()


from Camera import Camera
from ApplianceDetector import ApplianceDetector
from StateIdentifier import StateIdentifier
from HazardDetector import HazardDetector
import time

camera = Camera(0)
detector = ApplianceDetector("yolov3-tinyu.pt", camera)
state_identifier = StateIdentifier()
hazard_detector = HazardDetector(state_identifier, 5, 2)

while True:
    detector.detect_objects()
    detected_results = detector.get_detected_results()
    state_identifier.update_states(detected_results) 
    hazard_detector.get_hazards()
    time.sleep(3)


    