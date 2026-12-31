"""Challenge 1 · The connection to your observability service.

The shop calls only these three functions. It does not know which service you use.
Read the keys from environment variables (file .env). Never write a key in the code.
"""
from __future__ import annotations
from axiom_py import Client
from abc import ABC, abstractmethod

import os 
import requests 
from dotenv import load_dotenv


load_dotenv()

# Write the name of your service, as `make draw` gives it. Example: "PostHog".
SERVICE = "Umami"
class Observability(ABC):
    service: str
    @abstractmethod
    def track( self, event: str, user_id: str, properties:
 dict) -> None: ...
    @abstractmethod
    def capture_error(self, error: Exception, user_id: str, properties:
 dict) -> None: ...
    @abstractmethod
    def flush(self) -> None: ...
class UmamiObservability(Observability):
    service = "Umami"

    def track(self, event: str, user_id: str, properties: dict) -> None:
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
                headers={"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) Cestia/1.0"},
                timeout=5,
            )
            if not response.ok or "beep" in response.text:
                print("Umami no ha guardado el evento", response.text)
        except requests.RequestException as error:
            print("Umami no responde", error)

    def capture_error(self, error: Exception, user_id: str, properties: dict) -> None:
        self.track("error", user_id, {
            **properties,
            "error_type": type(error).__name__,
            "error_message": str(error),
        })

    def flush(self) -> None:
        pass


class AxiomObservability(Observability):
    service = "Axiom"

    def __init__(self) -> None:
        token = os.environ.get("AXIOM_TOKEN") or "missing-token"
        self.dataset = os.environ.get("AXIOM_DATASET", "cestia")
        self.client = Client(token=token, edge="us-east-1.aws.edge.axiom.co")
        self.client.session.mount("https://",requests.adapters.HTTPAdapter(max_retries=0))


    def track(self, event: str, user_id: str, properties: dict) -> None:
        doc = {"event": event, "user_id": user_id, **properties}
        try:
            self.client.ingest_events(self.dataset, [doc])
        except Exception as error:
            print("Axiom no responde", error)

    def capture_error(self, error: Exception, user_id: str, properties: dict) -> None:
        self.track("error", user_id, {
            **properties,
            "error_type": type(error).__name__,
            "error_message": str(error),
        })

    def flush(self) -> None:
        pass


ADAPTERS = {cls.service: cls for cls in [UmamiObservability, AxiomObservability]}


def create(service: str | None = None) -> Observability:
    name = service or os.environ.get("OBSERVABILITY_SERVICE") or SERVICE
    if name not in ADAPTERS:
        raise ValueError(f"Unknown observability service: {name}")
    return ADAPTERS[name]()






