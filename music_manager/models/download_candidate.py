from dataclasses import dataclass


@dataclass
class DownloadCandidate:
    url: str
    title: str
    confidence: float
