import math


class KitchenObject():
    def __init__ (self,label,box):
        self.box = box
        self.centre = ((box[0]+box[2])/2),((box[1]+box[3])/2)
        self.label = label

    def set_location(self,box):
        self.box = box
        self.centre = ((box[0]+box[2])/2),((box[1]+box[3])/2)
        
    def get_centre(self):
        return self.centre

    def get_label(self):
        return self.label
    
    def get_box(self):
        return self.box
    
    def set_box(self,box):
        self.box = box