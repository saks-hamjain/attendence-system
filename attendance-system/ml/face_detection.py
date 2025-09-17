from facenet_pytorch import MTCNN
from PIL import Image
import torch

class FaceDetector:
    def __init__(self, device=None):
        self.device = device or ('cuda' if torch.cuda.is_available() else 'cpu')
        self.mtcnn = MTCNN(keep_all=True, device=self.device)

    def detect_faces(self, image_path):
        img = Image.open(image_path)
        boxes, probs = self.mtcnn.detect(img)
        return boxes, probs
