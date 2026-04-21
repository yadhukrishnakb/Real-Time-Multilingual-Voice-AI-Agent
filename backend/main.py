import time
import base64
from fastapi import FastAPI, WebSocket
from dotenv import load_dotenv

from ai import get_ai_response
from memory import session_memory
from scheduler import check_and_book_slot

load_dotenv()

app = FastAPI()


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()

    session_id = str(id(websocket))
    session_memory[session_id] = []

    while True:
        data = await websocket.receive_json()

        start_time = time.time()

        user_audio_b64 = data.get("audio")
        language = data.get("language", "en")

        # ---- Step 1: "Fake STT layer" (replace with Whisper later)
        user_text = "[Voice Input Received] Please integrate Whisper STT"

        # ---- Step 2: scheduler logic
        schedule_result = check_and_book_slot(user_text)

        # ---- Step 3: AI response
        reply = await get_ai_response(
            user_text=user_text,
            language=language,
            memory=session_memory[session_id],
            schedule_info=schedule_result
        )

        # ---- Save memory
        session_memory[session_id].append({
            "user": user_text,
            "assistant": reply
        })

        latency = int((time.time() - start_time) * 1000)

        await websocket.send_json({
            "reply": reply,
            "latency_ms": latency
        })