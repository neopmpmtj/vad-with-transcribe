"""Find a listed phrase in a transcript. No model is used."""

import re
import unicodedata

from .config import Config

_WORD = re.compile(r"[^\W_]+", flags=re.UNICODE)


def found(text: str, config: Config | None = None) -> bool:
    """Return True when one configured phrase appears as whole words."""
    settings = Config() if config is None else config
    if not settings.enabled or not settings.phrases:
        return False
    words = _words(text)
    return any(_hit(words, _words(phrase)) for phrase in settings.phrases)


def _words(text: str) -> list[str]:
    normalized = unicodedata.normalize("NFD", text.casefold())
    stripped = "".join(ch for ch in normalized if unicodedata.category(ch) != "Mn")
    return _WORD.findall(stripped)


def _hit(words: list[str], phrase: list[str]) -> bool:
    if not phrase or len(phrase) > len(words):
        return False
    span = len(phrase)
    return any(words[i : i + span] == phrase for i in range(len(words) - span + 1))
