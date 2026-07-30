from abc import ABC, abstractmethod

from music_manager.models.track import Track


class Provider(ABC):
    @abstractmethod
    def supports(self, url: str) -> bool:
        """Returns True if this provider can handle the URL."""
        ...

    @abstractmethod
    def resolve(self, url: str) -> Track:
        """Returns metadata for the supplied URL."""
        ...
