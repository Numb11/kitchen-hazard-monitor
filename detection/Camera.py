import cv2
class Camera:
    def __init__ (self,system_cam):
        self.camera = cv2.VideoCapture(system_cam)
        self.camera.set(3,640)
        self.camera.set(4,480)

    def get_curr_frame(self):
        success, image = self.camera.read()
        
        return success,image
    
    def release_cam(self):
        self.camera.release()
        
        