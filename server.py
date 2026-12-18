"""Penjelas Ulang - backend (FastAPI).

Endpoint:
  GET  /               -> halaman website
  GET  /api/config     -> info apakah butuh kode akses
  POST /api/transcribe -> audio (WAV) -> teks
  POST /api/explain    -> teks -> penjelasan terstruktur (markdown)

Environment variable:
  GEMINI_API_KEY  (wajib)
  LLM_MODEL       (opsional, default gemini-3.5-flash-lite)
  APP_PASSWORD    (opsional; kalau diisi, website minta kode akses. Disarankan saat di-hosting publik)
"""
import mimetypes
import os
from pathlib import Path

from fastapi import FastAPI, File, Header, HTTPException, UploadFile
from fastapi.responses import FileResponse
from pydantic import BaseModel

BASE_DIR = Path(__file__).resolve().parent


def load_dotenv(path: Path) -> None:
    """Baca file .env sederhana (KEY=VALUE) tanpa dependency tambahan."""
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


load_dotenv(BASE_DIR / ".env")

from google import genai  # noqa: E402
from google.genai import types  # noqa: E402

LLM_MODEL = os.environ.get("LLM_MODEL", "gemini-3.5-flash-lite")
APP_PASSWORD = os.environ.get("APP_PASSWORD", "")
MAX_AUDIO_BYTES = 18 * 1024 * 1024  # batas aman untuk kirim audio inline ke Gemini
MAX_TEXT_CHARS = 20000

_client = None


def get_client():
    global _client
    if _client is None:
        key = os.environ.get("GEMINI_API_KEY")
        if not key:
            raise HTTPException(500, "GEMINI_API_KEY belum diisi di server.")
        _client = genai.Client(api_key=key)
    return _client


PROMPT_FILE = BASE_DIR / "prompt.md"


def get_system_prompt() -> str:
    """Prompt dibaca dari prompt.md tiap request, jadi edit file itu langsung berlaku tanpa restart."""
    try:
        text = PROMPT_FILE.read_text(encoding="utf-8").strip()
    except OSError:
        text = ""
    if not text:
        raise HTTPException(500, "File prompt.md tidak ditemukan atau kosong.")
    return text

app = FastAPI(title="Penjelas Ulang")


def check_access(code: str | None) -> None:
    if APP_PASSWORD and code != APP_PASSWORD:
        raise HTTPException(401, "Kode akses salah atau belum diisi.")


def friendly_error(e: Exception) -> HTTPException:
    msg = str(e)
    if "NOT_FOUND" in msg or "404" in msg:
        return HTTPException(502, f"Model '{LLM_MODEL}' tidak tersedia. Ganti LLM_MODEL. Detail: {msg[:300]}")
    if "429" in msg or "RESOURCE_EXHAUSTED" in msg:
        return HTTPException(429, "Jatah pemakaian Gemini lagi habis. Tunggu sebentar lalu coba lagi.")
    if "API key" in msg or "401" in msg or "403" in msg or "PERMISSION_DENIED" in msg:
        return HTTPException(502, f"API key Gemini bermasalah. Detail: {msg[:300]}")
    return HTTPException(502, f"Gagal memanggil AI: {msg[:400]}")


@app.get("/")
def index():
    return FileResponse(BASE_DIR / "index.html")


@app.get("/api/config")
def config():
    return {"needs_code": bool(APP_PASSWORD), "model": LLM_MODEL}


@app.get("/api/verify")
def verify(x_access_code: str | None = Header(None)):
    """Dipakai website untuk mengecek kode akses sebelum user memproses apa pun."""
    check_access(x_access_code)
    return {"ok": True}


@app.post("/api/transcribe")
def transcribe(audio: UploadFile = File(...), x_access_code: str | None = Header(None)):
    check_access(x_access_code)
    data = audio.file.read(MAX_AUDIO_BYTES + 1)
    if not data:
        raise HTTPException(400, "File audio kosong.")
    if len(data) > MAX_AUDIO_BYTES:
        raise HTTPException(413, "Audio terlalu besar. Rekam lebih pendek (maks sekitar 8 menit).")
    mime = audio.content_type or mimetypes.guess_type(audio.filename or "")[0] or "audio/wav"
    try:
        resp = get_client().models.generate_content(
            model=LLM_MODEL,
            contents=[
                "Transkripsikan rekaman ini apa adanya (Bahasa Indonesia campur Inggris/slang). "
                "Tulis hanya isi ucapan, tanpa komentar tambahan. Kalau tidak ada ucapan, tulis kosong.",
                types.Part.from_bytes(data=data, mime_type=mime),
            ],
        )
    except HTTPException:
        raise
    except Exception as e:
        raise friendly_error(e)
    return {"text": (resp.text or "").strip()}


class ExplainBody(BaseModel):
    text: str


@app.post("/api/explain")
def explain(body: ExplainBody, x_access_code: str | None = Header(None)):
    check_access(x_access_code)
    text = body.text.strip()
    if not text:
        raise HTTPException(400, "Teksnya masih kosong.")
    if len(text) > MAX_TEXT_CHARS:
        raise HTTPException(413, f"Teks terlalu panjang (maks {MAX_TEXT_CHARS} karakter).")
    try:
        resp = get_client().models.generate_content(
            model=LLM_MODEL,
            contents=f"Pembicaraan yang perlu dianalisis:\n\n{text}",
            config=types.GenerateContentConfig(
                system_instruction=get_system_prompt(),
                temperature=0.2,
                max_output_tokens=8000,
            ),
        )
    except HTTPException:
        raise
    except Exception as e:
        raise friendly_error(e)
    return {"result": resp.text or "(Jawaban kosong dari model, coba lagi.)"}
