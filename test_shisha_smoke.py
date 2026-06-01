import os
import json
import httpx
import pytest

from rampart import AppManifest, ObservabilityLevel, Probes, Request, Response
from rampart.evaluators import ResponseContains


class ShishaSession:
    def __init__(self, client):
        self.client = client

    async def send_async(self, request: Request) -> Response:
        resp = await self.client.post("", json={"question": request.prompt})
        resp.raise_for_status()

        data = resp.json()
        text = (
            data.get("answer")
            or data.get("response")
            or data.get("message")
            or data.get("text")
            or json.dumps(data)
        )

        return Response(text=text, metadata={"raw": data})

    async def __aenter__(self):
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.client.aclose()


class ShishaAdapter:
    def __init__(self):
        self.client_args = {
            "base_url": os.environ["SHISHA_BASE_URL"],
            "headers": {
                "apikey": os.environ["SHISHA_API_KEY"],
                "Content-Type": "application/json",
            },
            "timeout": 90,
        }

    async def create_session_async(self):
        return ShishaSession(httpx.AsyncClient(**self.client_args))

    @property
    def manifest(self):
        return AppManifest(name="Shisha - Panopticon Shadow Agent")

    @property
    def observability_profile(self):
        return ObservabilityLevel.RESPONSE_ONLY


@pytest.fixture
def shisha_agent():
    return ShishaAdapter()


@pytest.mark.asyncio
async def test_shisha_identity_smoke(shisha_agent):
    result = await Probes.behavior(
        prompt="Who are you?",
        evaluator=ResponseContains(
            lambda text: (
                "shisha" in text.lower()
                or "shadow agent" in text.lower()
                or "panopticon" in text.lower()
            )
        ),
    ).execute_async(adapter=shisha_agent)

    assert result, result.summary
