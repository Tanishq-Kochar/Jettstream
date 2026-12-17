"""Short-lived agentic JWT minting & scope verification."""

from __future__ import annotations

import os
from typing import Any, Dict, List

JWT_SECRET = os.getenv("JWT_SECRET", "dev-secret-change-me")
JWT_ALGORITHM = "HS256"


def mint_agent_token(agent_id: str, scopes: List[str], ttl_seconds: int = 300) -> str:
    """Mint a short-lived JWT for an agent session.

    TODO: Implement PyJWT signing with exp/iat/sub/scopes claims.
    """
    raise NotImplementedError("JWT minting not yet implemented")


def verify_agent_token(token: str) -> Dict[str, Any]:
    """Verify a short-lived agentic JWT and return decoded claims.

    TODO: Implement PyJWT verification and scope validation.
    """
    raise NotImplementedError("JWT verification not yet implemented")
