import music_manager.providers

from music_manager.providers.base import Provider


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
            raise ValueError(f"No provider found for {url}")

        return provider.resolve(url)
