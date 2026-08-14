from fastapi.testclient import TestClient

from music_manager.app import app
from music_manager.exceptions import ProviderError
from music_manager.models.track import Track


class FakeMusicManager:
    def __init__(self):
        self.downloaded_url = None

    def stats(self):
        return "Tracks: 10"

    def download(
        self,
        url,
        title=None,
        artist=None,
        album=None,
        year=None,
    ):
        self.downloaded_url = url


def test_index():
    fake_music = FakeMusicManager()

    import music_manager.app as app_module

    original_music = app_module.music
    app_module.music = fake_music

    try:
        client = TestClient(app)

        response = client.get("/")

        assert response.status_code == 200
        assert "Music Manager" in response.text
        assert "Tracks: 10" in response.text
    finally:
        app_module.music = original_music


def test_download():
    fake_music = FakeMusicManager()

    import music_manager.app as app_module

    original_music = app_module.music
    app_module.music = fake_music

    try:
        client = TestClient(app)

        response = client.post(
            "/download",
            data={"url": "https://www.youtube.com/watch?v=XsZZQPKLChY"},
            follow_redirects=False,
        )

        assert response.status_code == 303
        assert response.headers["location"] == "/?success=1"
        assert (
            fake_music.downloaded_url
            == "https://www.youtube.com/watch?v=XsZZQPKLChY"
        )
    finally:
        app_module.music = original_music


def test_download_provider_error():
    class FakeMusicManager:
        def stats(self):
            return "Tracks: 10"

        def download(
            self,
            url,
            title=None,
            artist=None,
            album=None,
            year=None,
        ):
            raise ProviderError("No provider found")

    import music_manager.app as app_module

    original_music = app_module.music
    app_module.music = FakeMusicManager()

    try:
        client = TestClient(app)

        response = client.post(
            "/download",
            data={"url": "https://example.com/not-supported"},
        )

        assert response.status_code == 400
        assert response.json() == {"detail": "No provider found"}
    finally:
        app_module.music = original_music


def test_download_unexpected_error():
    class FakeMusicManager:
        def stats(self):
            return "Tracks: 10"

        def download(
            self,
            url,
            title=None,
            artist=None,
            album=None,
            year=None,
        ):
            raise RuntimeError("something broke")

    import music_manager.app as app_module

    original_music = app_module.music
    app_module.music = FakeMusicManager()

    try:
        client = TestClient(app)

        response = client.post(
            "/download",
            data={"url": "https://example.com/test"},
        )

        assert response.status_code == 500
        assert response.json() == {"detail": "Internal server error"}
    finally:
        app_module.music = original_music


def test_index_success_message():
    class FakeMusicManager:
        def stats(self):
            return "Tracks: 10"

    import music_manager.app as app_module

    original_music = app_module.music
    app_module.music = FakeMusicManager()

    try:
        client = TestClient(app)

        response = client.get("/?success=1")

        assert response.status_code == 200
        assert response.context["success"] is True
    finally:
        app_module.music = original_music


def test_index_without_success_message():
    class FakeMusicManager:
        def stats(self):
            return "Tracks: 10"

    import music_manager.app as app_module

    original_music = app_module.music
    app_module.music = FakeMusicManager()

    try:
        client = TestClient(app)

        response = client.get("/")

        assert response.status_code == 200
        assert "Download completed successfully." not in response.text
    finally:
        app_module.music = original_music


def test_search():
    class FakeMusicManager:
        def search(self, query, limit=10):
            assert query == "Cartoon On & On"
            assert limit == 10

            return [
                Track(
                    title="On & On",
                    artists=["Cartoon", "Jéja", "Daniel Levi"],
                    album="On & On",
                    source_url=(
                        "https://music.youtube.com/watch?v=test-video-id"
                    ),
                )
            ]

    import music_manager.app as app_module

    original_music = app_module.music
    app_module.music = FakeMusicManager()

    try:
        client = TestClient(app)

        response = client.get(
            "/search",
            params={"q": "Cartoon On & On"},
        )

        assert response.status_code == 200

        data = response.json()

        assert len(data) == 1
        assert data[0]["title"] == "On & On"
        assert data[0]["artists"] == [
            "Cartoon",
            "Jéja",
            "Daniel Levi",
        ]
        assert data[0]["source_url"].endswith("test-video-id")

    finally:
        app_module.music = original_music


def test_search_empty_query():
    class FakeMusicManager:
        def search(self, query, limit=10):
            raise AssertionError("Search should not be called")

    import music_manager.app as app_module

    original_music = app_module.music
    app_module.music = FakeMusicManager()

    try:
        client = TestClient(app)

        response = client.get("/search", params={"q": "   "})

        assert response.status_code == 200
        assert response.json() == []

    finally:
        app_module.music = original_music