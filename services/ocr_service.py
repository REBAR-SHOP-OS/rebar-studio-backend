import os
from google.cloud import vision
import io
import json

# Prefer the credential path supplied by the environment (e.g. Render secret
# mount via render.yaml). Only fall back to the local dev key if the env var is
# not already set, so we never override the deployment's secret mount.
if not os.environ.get("GOOGLE_APPLICATION_CREDENTIALS"):
    os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = ".env/vision_key.json"

def extract_text_from_image(image_path: str) -> str:
    client = vision.ImageAnnotatorClient()
    with io.open(image_path, 'rb') as image_file:
        content = image_file.read()
    image = vision.Image(content=content)
    response = client.text_detection(image=image)
    return response.full_text_annotation.text