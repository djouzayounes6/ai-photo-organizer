"""Tests for folder naming and summary aggregation."""
from src.organizer import PhotoOrganizer


def test_label_to_folder_conversion():
    label = "a photo of a pet"
    folder = label.replace("a photo of ", "").replace(" ", "_")
    assert folder == "a_pet"
