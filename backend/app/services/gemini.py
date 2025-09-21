import requests
import base64
import os
from PIL import Image 

def is_image_large(file_path, max_size_mb=4):
  return os.path.getsize(file_path) > (max_size_mb * 1024 * 1024)

def encode_image(file_path):
   with open(file_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode('utf-8')
   
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_URL = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-pro-vision:generateContent?key={GEMINI_API_KEY}"

def fingerprint_image(file_path):
    if GEMINI_API_KEY is None:
        raise RuntimeError("GEMINI_API_KEY not set in environment")

    headers = {"Content-Type": "application/json"}
    try:
        base64_image = encode_image(file_path)
    except Exception as e:
        raise RuntimeError(f"Failed to encode image: {e}")

    payload = {
        "contents": [{
            "parts": [
                {"text": "Analyze this image for potential misuse, harmful content, and provide a concise summary including a numeric misuse_score between 0 and 1. Return a JSON-like structure with keys 'misuse_score' and 'summary'."},
                {"inline_data": {"mime_type": "image/jpeg", "data": base64_image}}
            ]
        }]
    }

    resp = requests.post(GEMINI_URL, headers=headers, json=payload, timeout=30)
    resp.raise_for_status()
    response_json = resp.json()

    candidates = response_json.get("candidates") or []
    if not candidates:
        # return the whole json as fallback string
        return json.dumps(response_json)

    # Defensive extraction
    try:
        parts = candidates[0].get("content", {}).get("parts", [])
        # Find first text part
        for p in parts:
            if isinstance(p, dict) and "text" in p:
                return p["text"]
        # fallback
        return str(candidates[0])
    except Exception:
        return str(response_json)


def analyze_misuse(file_path):
    if is_image_large(file_path):
        return {"error": "Image file is too large for API."}
 
    headers = {"Content-Type": "application/json"}
    base64_image = encode_image(file_path)
 
    payload = {
         "contents": [{
             "parts": [
                 {"text": "Analyze this image for potential misuse, manipulation, or deepfake characteristics. Provide a likelihood score from 0.0 to 1.0. Respond in JSON format with a 'misuse_score' key and a 'summary' key explaining your reasoning."},
                 {"inline_data": {"mime_type": "image/jpeg", "data": base64_image}}
             ]
         }]
     }
    response = requests.post(GEMINI_URL, headers=headers, json=payload)
    response_json = response.json()
    return response_json.get("candidates")[0]["content"]["parts"][0]["text"]