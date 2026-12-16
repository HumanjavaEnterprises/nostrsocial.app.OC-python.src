"""Challenge-response identity verification (verification not implemented yet)."""

from __future__ import annotations

import os
import time
from dataclasses import dataclass


@dataclass
class Challenge:
    """A verification challenge for proving npub ownership."""

    nonce: str
    target_npub: str
    created_at: float
    expires_at: float


def create_challenge(claimed_npub: str, ttl_seconds: float = 300) -> Challenge:
    """Create a challenge for a claimed npub to prove ownership.

    The contact must sign this nonce with their nsec to complete verification.
    """
    nonce = os.urandom(32).hex()
    now = time.time()
    return Challenge(
        nonce=nonce,
        target_npub=claimed_npub,
        created_at=now,
        expires_at=now + ttl_seconds,
    )


def verify_challenge(challenge: Challenge, signature: str) -> bool:
    """Verify a signed challenge response.

    Not implemented: verification requires relay-based message exchange,
    which this package does not perform yet.

    Raises:
        NotImplementedError: Always.
    """
    raise NotImplementedError(
        "Challenge verification requires relay interaction. "
        "It is not implemented in this package yet. "
        "Use create_challenge() to generate nonces now."
    )
