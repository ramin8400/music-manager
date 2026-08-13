import music_manager.providers

from music_manager.providers.base import Provider
from music_manager.exceptions import ProviderError


class ProviderRegistry:
    def __init__(self):
        self.providers = [cls() for cls in Provider.__subclasses__()]

    def get_provider(self, url: str):
        for provider in self.providers:
            if provider.supports(url):
                return provider
        return None

    def resolve(self, url: str):
        provider = self.get_provider(url)

        if provider is None:
            raise ProviderError(f"No provider found for {url}")

        return provider.resolve(url)

    def search(self, query: str, limit: int = 10):
        for provider in self.providers:
            if hasattr(provider, "search"):
                return provider.search(query, limit=limit)

        raise ProviderError("No search provider available")