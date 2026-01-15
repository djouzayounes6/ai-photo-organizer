"""Command line interface for the AI photo organizer."""
import argparse
import json

from src.organizer import PhotoOrganizer


def main():
    parser = argparse.ArgumentParser(description="Organize photos by content")
    parser.add_argument("source", help="folder containing photos")
    parser.add_argument("destination", help="target folder")
    parser.add_argument("--move", action="store_true", help="move instead of copy")
    args = parser.parse_args()
    summary = PhotoOrganizer(args.source, args.destination).organize(copy=not args.move)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
