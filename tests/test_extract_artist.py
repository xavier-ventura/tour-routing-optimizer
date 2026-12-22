import unittest
from src.extract_artist import get_artist_info


class TestExtractArtist(unittest.TestCase):

    def test_artista_existente(self):
        info = get_artist_info("Rosalia")
        self.assertIsNotNone(info)
        self.assertIn("name", info)
        self.assertGreater(info["fans"], 0)
        self.assertNotEqual(info["genre"], "Unknown")
        print("\nResultado obtenido:", info)

    def test_artista_inexistente(self):
        info = get_artist_info("zxqwerty_artista_que_no_existe_12345")
        self.assertIsNone(info)


if __name__ == "__main__":
    unittest.main()