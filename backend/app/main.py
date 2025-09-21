import os
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from backend.app.services import misuse, database, serpapi, gemini, monitoring
from backend.models.response import DetectionResponse
import uuid, shutil

UPLOAD_DIR = os.getenv("UPLOAD_DIR", "./uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)

app = FastAPI(title="ProtectAI Backend")

@app.on_event("startup")
def startup_event():
    try:
        database.init_db()
    except Exception as e:
        print("Database init error:", e)

# ✅ NEW CORS CONFIG (replaces old one)
frontend_url = os.getenv("FRONTEND_URL", "http://localhost")
origins = [frontend_url, "http://localhost:5173"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/analyze-image/", response_model=DetectionResponse)
async def analyze_image(file: UploadFile = File(...), uploader_id: str = None, image_name: str = None):
    # Save uploaded file
    try:
        filename = image_name or (file.filename if hasattr(file, 'filename') else f"upload_{uuid.uuid4()}")
        saved_path = os.path.join(UPLOAD_DIR, filename)
        with open(saved_path, "wb") as out_file:
            content = await file.read()
            out_file.write(content)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"file save error: {e}")

    fingerprint_text = ""
    serp_results = {}
    misuse_score = 0.0
    summary = ""

    # Run gemini fingerprint (best-effort)
    try:
        fingerprint_text = gemini.fingerprint_image(saved_path)
        # if the fingerprint_text looks like JSON, try to parse misuse_score/summary
        import json as _json
        try:
            parsed = _json.loads(fingerprint_text)
            misuse_score = float(parsed.get('misuse_score', 0.0)) if isinstance(parsed, dict) else 0.0
            summary = parsed.get('summary', '') if isinstance(parsed, dict) else str(parsed)
        except Exception:
            summary = str(fingerprint_text)[:1000]
    except Exception as e:
        fingerprint_text = f"error: {e}"

    # Run serpapi search if available
    try:
        serp_results = serpapi.search_image(saved_path)
    except Exception:
        serp_results = {}

    # Insert fingerprint into DB (best-effort)
    try:
        database.insert_fingerprint(filename, fingerprint_text)
    except Exception:
        pass

    # Build response following DetectionResponse model
    return DetectionResponse(
        image_name=filename,
        fingerprint=fingerprint_text,
        serp_results=serp_results,
        misuse_score=misuse_score,
        summary=summary
    )
