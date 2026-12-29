from datetime import datetime
from typing import Optional
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="WhatsApp & Instagram AI Booking Assistant", version="1.0.0")

BOOKINGS = []
OPS_NOTES = []

INTENT_RESPONSES = {
    "price": {
        "tr": "Guncel paketlerimiz ve kampanyalarimiz aktif. Bugun veya yarin icin uygun saat ayirmami ister misiniz?",
        "en": "Our current packages are available today. Would you like me to reserve a time slot for today or tomorrow?",
    },
    "book": {
        "tr": "Harika! Tercih ettiginiz gun, saat ve ad-soyad bilgisini yazin, randevunuzu hemen onaylayayim.",
        "en": "Great! Share your preferred date, time, and name so I can confirm your appointment immediately.",
    },
    "location": {
        "tr": "Merkez konumumuz her gun 09:00-22:00 aciktir. Google Haritalar konum linkini hemen paylasiyorum.",
        "en": "We are open daily 09:00-22:00 in the city center. Sharing our Google Maps pin right now.",
    },
}


class IncomingMessage(BaseModel):
    sender: str
    channel: str = "whatsapp"
    text: str
    lang: str = "tr"


class BookingRequest(BaseModel):
    customer_name: str
    phone: str
    slot: str
    service: Optional[str] = "General Consultation"


def classify_intent(text: str) -> str:
    t = text.lower()
    if t.startswith("/not ") or t.startswith("/note "):
        return "note"
    if any(k in t for k in ["fiyat", "ucret", "kac", "price", "cost", "paket"]):
        return "price"
    if any(k in t for k in ["randevu", "saat", "musait", "book", "slot", "appointment"]):
        return "book"
    if any(k in t for k in ["nerede", "adres", "konum", "location", "address", "maps"]):
        return "location"
    return "general"


@app.get("/health")
def health():
    return {"status": "online", "bookings_count": len(BOOKINGS), "notes_count": len(OPS_NOTES)}


@app.post("/webhook/message")
def handle_message(msg: IncomingMessage):
    intent = classify_intent(msg.text)
    if intent == "note":
        entry = {"sender": msg.sender, "note": msg.text.split(" ", 1)[1], "ts": datetime.utcnow().isoformat()}
        OPS_NOTES.append(entry)
        return {"intent": "note", "reply": "Not kaydedildi.", "saved": entry}
    lang = "en" if msg.lang == "en" else "tr"
    reply = INTENT_RESPONSES.get(intent, {}).get(
        lang,
        "Merhaba! Fiyat, randevu veya konum hakkinda sorabilirsiniz." if lang == "tr" else "Hi! Ask about prices, booking, or location.",
    )
    return {"channel": msg.channel, "intent": intent, "reply": reply}


@app.post("/bookings")
def create_booking(req: BookingRequest):
    record = req.model_dump()
    record["created_at"] = datetime.utcnow().isoformat()
    BOOKINGS.append(record)
    return {"confirmed": True, "booking": record}