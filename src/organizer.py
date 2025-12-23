"""Organize photos into folders based on predicted content labels."""
import shutil
from pathlib import Path

from .classifier import PhotoClassifier


class PhotoOrganizer:
    def __init__(self, source, destination, min_confidence=0.25):
        self.source = Path(source)
        self.destination = Path(destination)
        self.min_confidence = min_confidence
        self.classifier = PhotoClassifier()

    def organize(self, copy=True):
        summary = {}
        for path in sorted(self.source.rglob("*")):
            if path.suffix.lower() not in {".jpg", ".jpeg", ".png", ".heic"}:
                continue
            label, confidence = self.classifier.classify(path)[0]
            if confidence < self.min_confidence:
                label = "uncategorized"
            folder = self.destination / label.replace("a photo of ", "").replace(" ", "_")
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / path.name
            (shutil.copy2 if copy else shutil.move)(str(path), str(target))
            summary[label] = summary.get(label, 0) + 1
        return summary
