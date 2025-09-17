# Trainer script for registering student faces and building FAISS index
from face_detection import FaceDetector
from embeddings import FaceEmbedder
from faiss_index import FaissIndex
from PIL import Image
import os

class Trainer:
    def __init__(self, device=None):
        self.detector = FaceDetector(device)
        self.embedder = FaceEmbedder(device)
        self.index = FaissIndex(512)  # 512-dim for InceptionResnetV1
        self.student_embeddings = []
        self.student_ids = []

    def register_student(self, student_id, image_path):
        boxes, _ = self.detector.detect_faces(image_path)
        img = Image.open(image_path)
        if boxes is not None:
            for box in boxes:
                face = img.crop(box)
                embedding = self.embedder.get_embedding(face)
                self.student_embeddings.append(embedding)
                self.student_ids.append(student_id)

    def build_index(self):
        self.index.add_embeddings(self.student_embeddings)

    def save_index(self, path):
        # Save embeddings and IDs for later use
        import numpy as np
        np.savez(path, embeddings=self.student_embeddings, ids=self.student_ids)

    def load_index(self, path):
        import numpy as np
        data = np.load(path)
        self.student_embeddings = data['embeddings']
        self.student_ids = data['ids']
        self.build_index()
