from music_manager.registry import ProviderRegistry

def test_registry_search(monkeypatch):
    registry = ProviderRegistry()

    class FakeSearchProvider:
        def search(self, query, limit=10):
            assert query == "Cartoon On & On"
            assert limit == 5
            return ["result"]

    registry.providers = [FakeSearchProvider()]

    results = registry.search("Cartoon On & On", limit=5)

    assert results == ["result"]