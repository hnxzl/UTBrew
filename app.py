from __future__ import annotations

import json
import random
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List

from flask import Flask, jsonify, render_template, request


app = Flask(__name__)


DATA_PATH = Path(__file__).with_name("data.json")


@dataclass
class ChatData:
    """Struktur data yang dimuat dari data.json."""

    rules: List[Dict[str, Any]]
    fallback_responses: List[str]
    greetings: List[str]


def load_data() -> ChatData:
    """
    Memuat data rules dari data.json.
    Menggunakan json standar agar kompatibel dengan requirement.
    """
    with DATA_PATH.open("r", encoding="utf-8") as f:
        raw = json.load(f)
    return ChatData(
        rules=raw.get("rules", []),
        fallback_responses=raw.get("fallback_responses", []),
        greetings=raw.get("greetings", []),
    )


def normalize(text: str) -> str:
    """
    Normalisasi sederhana: lowercase dan hapus karakter selain huruf/angka/spasi.
    Membantu matching keyword yang robust.
    """
    text = text.lower()
    # Ganti karakter non-alfanumerik (kecuali spasi) jadi spasi
    text = re.sub(r"[^a-z0-9\sáéíóúàèìòùüñ]", " ", text)
    # Kompres spasi ganda
    text = re.sub(r"\s+", " ", text).strip()
    return text


def get_response(user_message: str, data: ChatData) -> str:
    """
    Core AI rule-based:
    - Normalisasi input.
    - Cek greeting cepat (kalau user belum sebut preferensi apapun).
    - Lakukan keyword matching terhadap setiap aturan di data.rules.
      Jika ada keyword yang muncul sebagai kata utuh di input, ambil random response dari kategori tersebut.
    - Jika tidak ada kecocokan, balas random dari fallback.

    Catatan desain:
    - Matching menggunakan pencarian substring kata-untuk-kata (regex \b) untuk menghindari false positive.
    - Mendukung beberapa sinonim pada setiap kategori (lihat data.json).
    - Tidak ada pembelajaran otomatis atau model ML.
    """
    if not user_message:
   
        return random.choice(data.greetings or ["Halo! Mau kopi apa hari ini?"])

    text = normalize(user_message)

   
    if text in {"hai", "halo", "hello", "hi"}:
        return random.choice(data.greetings or ["Halo! UTBrew di sini."])

  
    for rule in data.rules:
        keywords = [normalize(k) for k in rule.get("keyword", [])]
     
        escaped = [re.escape(k) for k in keywords if k]
        if not escaped:
            continue
        pattern = r"\b(" + "|".join(escaped) + r")\b"
        if re.search(pattern, text):
            responses = rule.get("responses", [])
            if responses:
                return random.choice(responses)

  
    if data.fallback_responses:
        return random.choice(data.fallback_responses)

    
    return "Aku baristamu hari ini. Sebut preferensi: pahit, manis, creamy, panas, dingin, atau jenis kopi favorit."


@app.route("/")
def index():
    
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    
    try:
        payload = request.get_json(silent=True) or {}
        user_message = str(payload.get("message", "")).strip()

        data = load_data()
        reply = get_response(user_message, data)

        return jsonify({"reply": reply})
    except Exception as exc: 
        
        return jsonify({"reply": "Lagi ada gangguan kecil di mesin. Coba lagi sebentar ya ☕."}), 200


if __name__ == "__main__":

    app.run(host="0.0.0.0", port=5000, debug=False)
