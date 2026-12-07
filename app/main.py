import io, os, time
from fastapi import FastAPI, File, Header, HTTPException, UploadFile
from PIL import Image, UnidentifiedImageError
from app.detector import CardDetector

app = FastAPI(title="CRAITracker AI Server", version="1.0.0", description="Online inference API for Clash Royale card detection")
MAX_IMAGE_BYTES = int(os.getenv("MAX_IMAGE_BYTES", str(8 * 1024 * 1024)))
API_KEY = os.getenv("CRAI_API_KEY", "").strip()
detector = CardDetector()

@app.get("/")
def root():
    return {"service": "CRAITracker AI Server", "health": "/health", "analyze": "/v1/analyze"}

@app.get("/health")
def health():
    return {"status": "ok", "model_ready": detector.ready, "model_message": detector.error or "model loaded"}

@app.post("/v1/analyze")
async def analyze(image: UploadFile = File(...), x_api_key: str | None = Header(default=None)):
    if API_KEY and x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid or missing API key")
    raw = await image.read()
    if not raw:
        raise HTTPException(status_code=400, detail="Empty image")
    if len(raw) > MAX_IMAGE_BYTES:
        raise HTTPException(status_code=413, detail="Image too large")
    try:
        img = Image.open(io.BytesIO(raw)).convert("RGB")
    except (UnidentifiedImageError, OSError):
        raise HTTPException(status_code=400, detail="Uploaded file is not a valid image")
    width, height = img.size
    if width < 100 or height < 100:
        raise HTTPException(status_code=400, detail="Image resolution is too small")
    started = time.time()
    if not detector.ready:
        return {"status": "model_not_configured", "model_ready": False,
                "message": "Server received the screen image, but trained Clash Royale model weights are not installed yet.",
                "model_error": detector.error, "detections": [], "image": {"width": width, "height": height}}
    detections = detector.predict(img)
    return {"status": "ok", "model_ready": True, "message": "Inference complete",
            "processing_ms": round((time.time()-started)*1000), "detections": detections,
            "image": {"width": width, "height": height}}
