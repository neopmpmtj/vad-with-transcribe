"""Output settings for a saved utterance."""

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Config:
    """Where a recording is written, and how loud the file is.

    preroll_s is how much audio from before speech was detected is kept.
    gain multiplies every sample. target_peak, when above zero, then
    scales that result so the loudest sample equals target_peak.
    """

    directory: Path = Path("recordings")
    preroll_s: float = 1.5
    gain: float = 1.0
    target_peak: float = 0.45
