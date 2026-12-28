from ultralytics import YOLO

class ApplianceDetector:
    def __init__(self, model, camera_instance):
        self.model = YOLO("yolov3-tinyu.pt")
        self.filter_classes = {69:"oven", 41:"cup",40:"bottle", 0:"person",39:"bottle"}
        self.camera = camera_instance
        self.detected_objects = {}

    def detect_objects(self, image = None):
        if image is not None:
            frame = image
        if image is None:
            success,frame = self.camera.get_curr_frame()
            if not success:   
                raise Exception("Camera failure, check camera connection/configuration")
            
        detection_results = self.model(frame, stream=True)
        self.detected_objects = []

        for result in detection_results:
            boxes = result.boxes

            for box in boxes:
                class_id = int(box.cls[0]) 
                if class_id in self.filter_classes.keys():
                    object_coord = box.xyxy[0].tolist()
                    probability = float(box.conf[0])
                    label = self.filter_classes[class_id]

                    self.detected_objects.append({
                        "object": label,
                        "probability": probability,
                        "box": object_coord})
                    
    def get_detected_results(self):

        return self.detected_objects
    
