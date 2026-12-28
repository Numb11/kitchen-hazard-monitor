from Camera import Camera
from ApplianceDetector import ApplianceDetector
from StateIdentifier import StateIdentifier
import sys
import time
import cv2


if len(sys.argv) != 2:
    sys.exit("Usage: python testscript.py <image>")
frame = cv2.imread(sys.argv[1])

camera = Camera(0)
detector = ApplianceDetector("yolov3-tinyu.pt", camera)
state_identifier = StateIdentifier()
detector.detect_objects(frame)
detected_results = detector.get_detected_results()
state_identifier.update_states(detected_results) 
states = state_identifier.get_states()
print("Detected objects:", states)
print(states["oven"][0].get_overlapping())