import io
import os
import secrets
from datetime import datetime
from typing import Optional

from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI, Depends, HTTPException
from fastapi.responses import StreamingResponse, JSONResponse, HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import APIKeyHeader
from pydantic import BaseModel

import edge_tts

# ─── Auth ────────────────────────────────────────────────────────────────────
API_SECRET = os.getenv("API_SECRET", secrets.token_urlsafe(32))

app = FastAPI(
    title="Neural TTS API",
    description="Production-ready multilingual AI Text-to-Speech API powered by Microsoft Edge Neural Voices, FastAPI, and Docker.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)

def verify_api_key(x_api_key: Optional[str] = Depends(api_key_header)):
    if x_api_key is None:
        raise HTTPException(status_code=401, detail="Missing API key — include 'X-API-Key' header.")
    if not secrets.compare_digest(x_api_key, API_SECRET):
        raise HTTPException(status_code=401, detail="Invalid API key.")
    return True


# ─── Models ──────────────────────────────────────────────────────────────────
class TTSRequest(BaseModel):
    text: str
    voice: str = "en-US-JennyNeural"
    rate: str = "+0%"
    pitch: str = "+0Hz"
    volume: str = "+0%"
    style: Optional[str] = None
    style_degree: Optional[str] = None
    use_ssml: bool = False

class HealthResponse(BaseModel):
    status: str
    timestamp: str
    version: str


# ─── SSML helper ─────────────────────────────────────────────────────────────
def wrap_ssml(text, voice, rate, pitch, volume, style, style_degree) -> str:
    if style:
        degree_attr = f' styledegree="{style_degree}"' if style_degree else ""
        inner = f'<mstts:express-as style="{style}"{degree_attr}>{text}</mstts:express-as>'
    else:
        inner = text
    return f"""<speak version="1.0"
  xmlns="http://www.w3.org/2001/10/synthesis"
  xmlns:mstts="http://www.w3.org/2001/mstts"
  xml:lang="en-US">
  <voice name="{voice}">
    <prosody rate="{rate}" pitch="{pitch}" volume="{volume}">
      {inner}
    </prosody>
  </voice>
</speak>""".strip()


# ─── Routes ──────────────────────────────────────────────────────────────────
@app.get("/", response_class=HTMLResponse, include_in_schema=False)
async def homepage():
    html_path = os.path.join(os.path.dirname(__file__), "static", "index.html")
    if os.path.exists(html_path):
        with open(html_path, "r", encoding="utf-8") as f:
            return HTMLResponse(content=f.read())
    return HTMLResponse("<h1>Edge TTS API</h1><p>Visit <a href='/docs'>/docs</a></p>")


@app.get("/health", response_model=HealthResponse)
async def health_check():
    return HealthResponse(
        status="healthy",
        timestamp=datetime.utcnow().isoformat(),
        version="1.0.0",
    )


@app.get("/voices")
async def list_voices(q: Optional[str] = None, _auth: bool = Depends(verify_api_key)):
    """Return available TTS voices, optionally filtered by query string."""
    voices = await edge_tts.list_voices()
    if q:
        q_lower = q.lower()
        voices = [
            v for v in voices
            if q_lower in v.get("ShortName", "").lower()
            or q_lower in v.get("Locale", "").lower()
            or q_lower in v.get("FriendlyName", "").lower()
        ]
    return JSONResponse([
        {
            "ShortName": v.get("ShortName"),
            "Locale": v.get("Locale"),
            "Gender": v.get("Gender"),
            "FriendlyName": v.get("FriendlyName"),
        }
        for v in voices
    ])


@app.post("/tts")
async def synthesize(req: TTSRequest, _auth: bool = Depends(verify_api_key)):
    """Convert text to speech and return an MP3 audio stream."""
    if not req.text.strip():
        return JSONResponse({"error": "text is empty"}, status_code=400)

    text_to_speak = req.text
    is_ssml = False

    if req.use_ssml or req.style:
        text_to_speak = wrap_ssml(
            req.text, req.voice, req.rate, req.pitch, req.volume,
            req.style, req.style_degree,
        )
        is_ssml = True

    communicate = edge_tts.Communicate(
        text=text_to_speak,
        voice=req.voice,
        rate=req.rate if not is_ssml else "+0%",
        pitch=req.pitch if not is_ssml else "+0Hz",
        volume=req.volume if not is_ssml else "+0%",
    )

    audio_bytes = bytearray()
    async for chunk in communicate.stream():
        if chunk["type"] == "audio":
            audio_bytes.extend(chunk["data"])

    return StreamingResponse(
        io.BytesIO(audio_bytes),
        media_type="audio/mpeg",
        headers={"Content-Disposition": 'inline; filename="tts.mp3"'},
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=int(os.getenv("PORT", 8000)))
