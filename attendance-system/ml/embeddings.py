from facenet_pytorch import InceptionResnetV1
from PIL import Image
import torch
import numpy as np

class FaceEmbedder:
    def __init__(self, device=None):
        self.device = device or ('cuda' if torch.cuda.is_available() else 'cpu')
        self.model = InceptionResnetV1(pretrained='vggface2').eval().to(self.device)

    def get_embedding(self, face_img):
        img = face_img.resize((160, 160))
        img = np.array(img).astype(np.float32) / 255.0
        img = torch.tensor(img).permute(2, 0, 1).unsqueeze(0).to(self.device)
        embedding = self.model(img)
        return embedding.detach().cpu().numpy()[0]
