# 🎤 Neural TTS API

> **Production-ready multilingual AI Text-to-Speech API** powered by Microsoft Edge Neural Voices, FastAPI, and Docker — supports 100+ neural voices, English, Bengali, SSML emotion control, and ships with a beautiful web UI.

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.109+-green?logo=fastapi)
![Docker](https://img.shields.io/badge/Docker-ready-blue?logo=docker)
![License](https://img.shields.io/badge/license-MIT-green)
![edge-tts](https://img.shields.io/badge/edge--tts-6.1.9+-purple)
![Voices](https://img.shields.io/badge/voices-100%2B-orange)
![Multilingual](https://img.shields.io/badge/multilingual-EN%20%7C%20BN%20%7C%20HI%20%7C%20AR-blueviolet)

---

## ✨ Features

- 🗣️ **100+ Neural Voices** — English, Bengali (bn-BD), Hindi, Arabic, Spanish, and more
- 🎭 **Emotion & Style Control** — cheerful, sad, angry, excited, whispering, newscast via SSML
- 🎛️ **Fine-tuned Audio** — adjustable speed, pitch, and volume per request
- 🔐 **API Key Auth** — secure `X-API-Key` header authentication
- 🖥️ **Web UI included** — built-in tester at `/` (no extra setup needed)
- 🐳 **Docker ready** — single `docker compose up` to deploy
- ⚡ **Streaming audio** — MP3 response, plays directly in browser or saves to file
- 📋 **OpenAPI docs** — auto-generated Swagger UI at `/docs`

---

## 📸 Screenshots

<p align="center">
  <img src="docs/screenshots/screenshot1.svg" alt="Edge TTS Tester - Connected UI" width="800"/>
</p>

<p align="center">
  <img src="docs/screenshots/screenshot2.svg" alt="Edge TTS Tester - Controls and cURL" width="800"/>
</p>

---

## 🚀 Quick Start

### Option 1 — Docker (recommended)

```bash
# 1. Clone the repo
git clone https://github.com/israfeelmasum/neural-tts-api.git
cd neural-tts-api

# 2. Generate a secret key and create .env
cp .env.example .env
python -c "import secrets; print('API_SECRET=' + secrets.token_urlsafe(32))" >> .env

# 3. Start
docker compose up -d

# API is now live at http://localhost:8000
```

### Option 2 — Local Python

```bash
git clone https://github.com/israfeelmasum/neural-tts-api.git
cd neural-tts-api

python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate

pip install -r requirements.txt

cp .env.example .env
# Edit .env and set your API_SECRET

python main.py
# Open http://localhost:8000
```

---

## 🔑 Authentication

All API endpoints (except `/health`) require the `X-API-Key` header:

```bash
curl -H "X-API-Key: your-secret-key" https://your-api.example.com/voices
```

Set `API_SECRET` in your `.env` file. Generate a secure key:

```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

---

## 📡 API Reference

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| `GET` | `/` | ❌ | Web UI tester |
| `GET` | `/health` | ❌ | Health check |
| `GET` | `/voices?q=en` | ✅ | List/search voices |
| `POST` | `/tts` | ✅ | Generate speech (MP3) |
| `GET` | `/docs` | ❌ | Swagger UI |

### POST `/tts` — Request Body

```json
{
  "text": "Hello! This is Edge TTS.",
  "voice": "en-US-JennyNeural",
  "rate": "+10%",
  "pitch": "+0Hz",
  "volume": "+0%",
  "style": "cheerful",
  "style_degree": "1.5",
  "use_ssml": false
}
```

| Field | Type | Default | Description |
|-------|------|---------|-------------|
| `text` | string | required | Text to synthesize |
| `voice` | string | `en-US-JennyNeural` | Voice short name |
| `rate` | string | `+0%` | Speed: `-50%` to `+100%` |
| `pitch` | string | `+0Hz` | Pitch: `-50Hz` to `+50Hz` |
| `volume` | string | `+0%` | Volume: `-50%` to `+50%` |
| `style` | string | `null` | Emotion style (SSML) |
| `style_degree` | string | `null` | Style intensity `0.01`–`2` |
| `use_ssml` | bool | `false` | Force SSML mode |

### Example — cURL

```bash
# Basic English TTS
curl -X POST https://your-api.example.com/tts \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your-secret-key" \
  -d '{"text": "Hello world!", "voice": "en-US-JennyNeural"}' \
  --output speech.mp3

# Bengali TTS
curl -X POST https://your-api.example.com/tts \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your-secret-key" \
  -d '{"text": "হ্যালো! কেমন আছেন?", "voice": "bn-BD-NabanitaNeural"}' \
  --output bengali.mp3

# With emotion style
curl -X POST https://your-api.example.com/tts \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your-secret-key" \
  -d '{"text": "I am so excited!", "voice": "en-US-JennyNeural", "style": "excited"}' \
  --output excited.mp3
```

### Example — Python

```python
import requests

API_URL = "https://your-api.example.com"
API_KEY = "your-secret-key"

response = requests.post(
    f"{API_URL}/tts",
    headers={"X-API-Key": API_KEY},
    json={
        "text": "Hello from Python!",
        "voice": "en-US-JennyNeural",
        "rate": "+10%",
    },
)

with open("output.mp3", "wb") as f:
    f.write(response.content)
```

---

## 🎭 Available Emotion Styles

| Style | Description |
|-------|-------------|
| `cheerful` | Happy and upbeat |
| `sad` | Sorrowful tone |
| `angry` | Intense and harsh |
| `excited` | High energy |
| `friendly` | Warm and approachable |
| `whispering` | Soft and quiet |
| `shouting` | Loud and forceful |
| `hopeful` | Optimistic |
| `empathetic` | Caring and sympathetic |
| `newscast` | Professional broadcast |
| `customerservice` | Polite and helpful |

> **Note:** Not all voices support all styles. SSML is automatically applied when `style` is set.

---

## 🌍 Popular Voices

| Voice | Language | Gender |
|-------|----------|--------|
| `en-US-JennyNeural` | English (US) | Female |
| `en-US-GuyNeural` | English (US) | Male |
| `en-US-AriaNeural` | English (US) | Female |
| `bn-BD-NabanitaNeural` | Bengali (BD) | Female |
| `bn-BD-PradeepNeural` | Bengali (BD) | Male |
| `bn-IN-TanishaaNeural` | Bengali (IN) | Female |
| `en-GB-SoniaNeural` | English (UK) | Female |
| `en-AU-NatashaNeural` | English (AU) | Female |
| `hi-IN-SwaraNeural` | Hindi (IN) | Female |
| `ar-SA-ZariyahNeural` | Arabic (SA) | Female |

Search all voices: `GET /voices?q=bn` — returns all Bengali voices.

---

## ⚙️ Configuration

| Variable | Default | Description |
|----------|---------|-------------|
| `API_SECRET` | auto-generated | API authentication key |
| `PORT` | `8000` | Server port |
| `HOST` | `0.0.0.0` | Server bind address |

---

## 🐳 Docker

```bash
# Build image
docker build -t neural-tts-api .

# Run
docker run -d \
  -p 8000:8000 \
  -e API_SECRET=your-secret-key \
  --name tts-api \
  neural-tts-api

# With docker compose
docker compose up -d
```

### With Traefik (HTTPS + custom domain)

See the commented section in `docker-compose.yml` for Traefik integration with automatic Let's Encrypt SSL.

---

## 📁 Project Structure

```
neural-tts-api/
├── main.py              # FastAPI application
├── requirements.txt     # Python dependencies
├── Dockerfile           # Container definition
├── docker-compose.yml   # Docker Compose config
├── .env.example         # Environment template
├── .gitignore
├── static/
│   └── index.html       # Web UI tester
└── docs/
    └── screenshots/     # UI screenshots
```

---

## 📝 License

MIT License — free for personal and commercial use.
