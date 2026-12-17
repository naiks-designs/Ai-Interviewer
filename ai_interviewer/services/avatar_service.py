from __future__ import annotations

import os
from typing import Protocol


class AvatarProvider(Protocol):
    def initialize_session(self) -> bool: ...
    def present_question(self, text: str) -> None: ...
    def get_response_or_transcript(self) -> str | None: ...
    def end_session(self) -> None: ...


class BeyondPresenceAvatarAdapter:
    """Safe, provider-independent placeholder adapter.

    Beyond Presence account access and endpoint names must be verified from the
    provider's current documentation. This adapter intentionally keeps video
    mode clearly unavailable until real SDK credentials and capabilities exist.
    """

    def __init__(self):
        self.available = bool(os.getenv("BEYOND_PRESENCE_API_KEY"))

    def initialize_session(self) -> bool:
        if not self.available:
            return False
        # A real provider SDK would authenticate and create a room/session here.
        return False

    def present_question(self, text: str) -> None:
        raise RuntimeError("Beyond Presence capabilities have not been verified for this app.")

    def get_response_or_transcript(self) -> str | None:
        return None

    def end_session(self) -> None:
        return None


def create_avatar_adapter() -> BeyondPresenceAvatarAdapter:
    return BeyondPresenceAvatarAdapter()
