import math
from Appliance import Appliance
from KitchenObject import KitchenObject

class StateIdentifier:
    def __init__ (self):
        self.objects = {"oven":[],"cup":[],"bottle":[],"person":[]}
        self.appliance_labels = ["oven"]
        self.interaction_time = 5
        self.max_objects = {"oven":1,"cup":1,"bottle":2,"person":1}
        
    def update_states(self, detected_objects):
        if len(detected_objects) == 0:
            return None #sleep
        
        temp_objects = {"oven":[],"cup":[],"bottle":[],"person":[]}
        obj_cache = []
        #remove objects in self.objects that arent in detected_objects
        for object in detected_objects:
            detected_obj_label = object["object"]

            if self.objects[detected_obj_label]:
                for prev_detected_obj in self.objects[detected_obj_label]:
                    if (self.__is_similar_location(prev_detected_obj.get_box(),object["box"])): #Assume same obj has same coords
                        temp_objects[detected_obj_label].append(prev_detected_obj)
                        
                        if isinstance(prev_detected_obj,Appliance):
                            prev_detected_obj.increment_active_time()
                        prev_detected_obj.set_box(object["box"])
                        break

                    elif self.max_objects[detected_obj_label] > len(self.objects[detected_obj_label]):
                        if detected_obj_label in self.appliance_labels:
                            temp_objects[detected_obj_label].append(Appliance(detected_obj_label,object["box"]))
                        else:
                            temp_objects[detected_obj_label].append(KitchenObject(detected_obj_label,object["box"]))
                    
            elif self.max_objects[detected_obj_label] > len(self.objects[detected_obj_label]):
                        if detected_obj_label in self.appliance_labels:
                            temp_objects[detected_obj_label].append(Appliance(detected_obj_label,object["box"]))
                        else:
                            temp_objects[detected_obj_label].append(KitchenObject(detected_obj_label,object["box"]))

        self.objects = temp_objects

        #UPDATE APPLAINCE ACTIVE STATUS 
        for appliance_lb in self.appliance_labels:
            if self.objects[appliance_lb]:
                for appliance_object in self.objects[appliance_lb]:
                    for person_object in self.objects["person"]:
                        if appliance_object.is_overlapping(person_object):
                            appliance_object.increment_interaction()
                            
                        else:
                            appliance_object.reset_interaction_timer()

                        if appliance_object.get_interaction() > self.interaction_time: #Appliance interactedw ith more than 30 frames
                            
                            appliance_object.switch_status()
                    for lbl in self.objects:
                        if not(lbl in self.appliance_labels):
                            for kitchen_obj in self.objects[lbl]:
                                obj_cache.append(kitchen_obj)
                    print("Obj_cache:",obj_cache)
                    appliance_object.update_overlapping(obj_cache)

    def __calculate_euclidian(self,point1,point2):
        return math.sqrt((point2[0]-point1[0])**2+(point2[1]-point1[1])**2)

    def get_states(self):
        return self.objects

    def get_overlapping(self):
        return self.overlapping_appliances

    def __is_similar_location(self,box1,box2):
        centre1 = ((box1[0]+box1[2])/2),((box1[1]+box1[3])/2)
        centre2 = ((box2[0]+box2[2])/2),((box2[1]+box2[3])/2)

        if self.__calculate_euclidian(centre1,centre2) < 40:
            return True
        
    def get_objects(self):
        return self.objects