# Simple in-memory slots (demo version)

available_slots = {
    "doctor_a": ["10:00", "11:00", "15:00"],
    "doctor_b": ["09:00", "13:00", "17:00"]
}


def check_and_book_slot(user_text):
    text = user_text.lower()

    # simple rule-based demo logic
    if "doctor a" in text:
        return {
            "doctor": "doctor_a",
            "slots": available_slots["doctor_a"]
        }

    if "doctor b" in text:
        return {
            "doctor": "doctor_b",
            "slots": available_slots["doctor_b"]
        }

    return {
        "message": "No doctor selected yet",
        "available_doctors": list(available_slots.keys())
    }