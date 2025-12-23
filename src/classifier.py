"""Zero-shot content classification for personal photo libraries."""
import torch
import clip

CATEGORIES = [
    "a landscape photo", "a portrait of a person", "a photo of food",
    "a photo of a pet", "a screenshot", "a document or receipt",
    "a city street", "a photo of a building", "a sports photo",
]


class PhotoClassifier:
    def __init__(self, categories=None):
        self.categories = categories or CATEGORIES
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.model, self.preprocess = clip.load("ViT-B/32", device=self.device)
        self.text_features = self._encode_prompts()

    def _encode_prompts(self):
        tokens = clip.tokenize(self.categories).to(self.device)
        with torch.no_grad():
            features = self.model.encode_text(tokens)
        return features / features.norm(dim=-1, keepdim=True)

    def classify(self, image):
        from PIL import Image
        if isinstance(image, str):
            image = Image.open(image).convert("RGB")
        tensor = self.preprocess(image).unsqueeze(0).to(self.device)
        with torch.no_grad():
            image_features = self.model.encode_image(tensor)
        image_features /= image_features.norm(dim=-1, keepdim=True)
        probs = (image_features @ self.text_features.T).softmax(dim=-1)[0]
        ranked = sorted(zip(self.categories, probs.tolist()), key=lambda x: -x[1])
        return ranked
