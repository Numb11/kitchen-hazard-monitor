from NotificationController import NotificationController
import time
import asyncio
from multiprocessing import Process

class HazardDetector:
    def __init__(self,state_identifier_obj, max_appliance_time, avg_interaction_time):
        self.hazards = []
        self.objects = state_identifier_obj.get_objects()
        self.state_identifier = state_identifier_obj
        self.hazard_pairs = {"oven":["cup","bottle"]}
        self.appliances = ["oven"]
        self.max_appliance_time = max_appliance_time
        self.average_interaction_time = avg_interaction_time
        self.hazard_codes = {200:"Device left on past duration"}
        self.notification_controller = NotificationController("00002a06-0000-1000-8000-00805f9b34fb")
        

    def get_hazards(self):
        self.objects = self.state_identifier.get_objects()
        for obj_lbl in self.objects:
            if obj_lbl in self.appliances:
                #HAS IT BEEN SWITCHED ON FOR LONGER THAN MAX TIME
                
                for appliance in self.objects[obj_lbl]:
                    if appliance.get_active_time() > self.max_appliance_time:
                        print("ACTIVE TIME:",appliance.get_active_time())
                        self.notify_user(f"{obj_lbl} has been left switched on for too long, turn it off")

                    overlapping_objects = appliance.get_overlapping()
                    print("Overlapping objects",overlapping_objects)
                    for overlapping_obj in overlapping_objects:
                        if overlapping_obj.get_label() in self.hazard_pairs[obj_lbl] and overlapping_objects[overlapping_obj] > self.average_interaction_time:
                            self.notify_user(f"Move the {overlapping_obj.get_label()} from the {obj_lbl}")
            
    def notify_user(self, message):
        self.notify_wearable()
        self.verbally_notify_user(message)

    def verbally_notify_user(self, message):
        import pyttsx3
        self.text_engine = pyttsx3.init()
        self.text_engine.say(message)
        self.text_engine.runAndWait()
        del self.text_engine
    def notify_wearable(self):
        if not self.notification_controller.get_notification_status():
            asyncio.run(self.notification_controller.notify())

    