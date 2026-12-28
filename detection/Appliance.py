import math
from KitchenObject import KitchenObject

class Appliance(KitchenObject):
    def __init__ (self,label,box):
        super().__init__(label,box)
        self.active = False
        self.active_time = 0
        self.interact_timer = 0
        self.overlappingobjs = {} #{}
        self.safety_radius = 300

    def update_overlapping(self,objs):
        temp = {}
        for obj in objs:
            if self.is_overlapping(obj):
                if obj in self.overlappingobjs:
                    temp[obj] = (self.overlappingobjs[obj] + 1)
                else:
                    temp.update({obj:0})


        self.overlappingobjs = temp
            
            #Keeping track of overlapping objs

    def get_status(self):
        return self.active
    
    def increment_active_time(self):
        if self.active:
            self.active_time = self.active_time + 1

    def switch_status(self):
        if self.active:
            self.active = False
            self.active_time = 0
        else:
            self.active = True
            self.active_time = self.active_time + 1
        print("DEVICE NOW:", self.active)

    def get_active_time(self):
        return self.active_time
    
    def increment_interaction(self):
        self.interact_timer = self.interact_timer + 1
        print("Interaction_timer:",self.interact_timer)
    
    def reset_interaction_timer(self):
        self.interact_timer = 0

    def get_interaction(self):
        return self.interact_timer
    
    def get_overlapping(self):
        return self.overlappingobjs
    
    def is_overlapping(self,object):
        distance = self.calculate_euclidian(self.centre, object.get_centre())
        print("checking overlap",object.get_label())
        if distance < self.safety_radius:
            return True
        else:
            return False
        
    def calculate_euclidian(self,point1,point2):
        return math.sqrt((point2[0]-point1[0])**2+(point2[1]-point1[1])**2)
