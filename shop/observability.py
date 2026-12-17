"""Challenge 1 · The connection to your observability service.

The shop calls only these three functions. It does not know which service you use.
Read the keys from environment variables (file .env). Never write a key in the code.
"""
from __future__ import annotations
import os 
import requests 
from dotenv import load_dotenv
from dotenv import load_dotenv

load_dotenv()

# Write the name of your service, as `make draw` gives it. Example: "PostHog".
SERVICE = "Umami"


def track(event: str, user_id: str, properties: dict) -> None:
    payload = {
        "website": os.environ.get("UMAMI_WEBSITE_ID"),
        "hostname": "cestia.example",
        "url": "/",
        "name": event,
        "id": user_id,
        "data": properties,
    }
    try:
        response = requests.post(
            "https://gateway.umami.is/api/send",
            json={"type": "event", "payload": payload},
            headers={"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) Cestia/1.0"}, timeout=1,
        )
        if not response.ok or "beep" in response.text:
            print("Umami no ha guardado el evento",
                  response.text)
    except requests.RequestException as error:
        print("Umami no responde", error)

def capture_error(error: Exception, user_id: str, properties: dict) -> None:
    """Send one error (exception) that occurred during a request of the user `user_id`."""
    track("error", user_id, {
        **properties,
        "error_type": type(error).__name__,
        "error_message": str(error),
    })


def flush() -> None:
    """Make sure that all the events are sent. The programs call it before they stop."""
    pass

