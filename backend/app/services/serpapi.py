# services/serpapi.py
import os
import requests

SERPAPI_KEY = os.getenv("SERPAPI_KEY")
IMGUR_CLIENT_ID = os.getenv("IMGUR_CLIENT_ID")

def upload_to_imgur(image_path: str) -> str:
    """
    Upload image to Imgur, return public URL.
    """
    headers = {"Authorization": f"Client-ID {IMGUR_CLIENT_ID}"}
    with open(image_path, "rb") as img:
        response = requests.post(
            "https://api.imgur.com/3/image",
            headers=headers,
            files={"image": img}
        )
    if response.status_code != 200:
        raise Exception(f"Imgur upload failed: {response.text}")
    return response.json()["data"]["link"]

def reverse_image_search(image_path: str):
    """
    Upload image to Imgur, then perform reverse image search using SerpAPI.
    """
    if not SERPAPI_KEY:
        raise Exception("SERPAPI_KEY not set in environment")
    if not IMGUR_CLIENT_ID:
        raise Exception("IMGUR_CLIENT_ID not set in environment")

    # Step 1: Upload to Imgur
    public_url = upload_to_imgur(image_path)

    # Step 2: Call SerpAPI
    url = "https://serpapi.com/search"
    params = {
        "engine": "google_reverse_image",
        "image_url": public_url,
        "api_key": SERPAPI_KEY
    }
    response = requests.get(url, params=params)

    if response.status_code != 200:
        raise Exception(f"SerpAPI request failed: {response.text}")

    return response.json()
# Defensive checks
if not SERPAPI_KEY:
    print('Warning: SERPAPI_KEY not set')
if not IMGUR_CLIENT_ID:
    print('Warning: IMGUR_CLIENT_ID not set')
