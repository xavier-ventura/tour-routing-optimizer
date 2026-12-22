import unittest
from src.extract_spotify import get_artist_info


class TestExtractSpotify(unittest.TestCase):

    def test_artista_existente(self):
        info = get_artist_info("Rosalía")
        self.assertIsNotNone(info)
        self.assertIn("name", info)
        self.assertIsInstance(info["genres"], list)

        if info["popularity"] is not None:
            self.assertIsInstance(info["popularity"], int)
            self.assertGreaterEqual(info["popularity"], 0)
            self.assertLessEqual(info["popularity"], 100)

        print("\nResultado obtenido:", info)

    def test_artista_inexistente(self):
        info = get_artist_info("zxqwerty_artista_que_no_existe_12345")
        self.assertIsNone(info)


if __name__ == "__main__":
    unittest.main()