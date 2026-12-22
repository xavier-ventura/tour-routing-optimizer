import unittest
from src.extract_setlist import get_artist_concerts_in_country


class TestExtractSetlist(unittest.TestCase):

    def test_conciertos_espana(self):
        concerts = get_artist_concerts_in_country("Rosalía", country_code="ES", max_pages=1)
        self.assertIsInstance(concerts, list)
        self.assertGreater(len(concerts), 0)
        self.assertIn("city", concerts[0])
        self.assertIn("venue", concerts[0])
        print(f"\nConciertos encontrados: {len(concerts)}")
        print("Muestra de los 3 primeros:", concerts[:3])

    def test_artista_sin_conciertos(self):
        concerts = get_artist_concerts_in_country("zxqwerty_artista_inexistente_12345", country_code="ES")
        self.assertEqual(concerts, [])


if __name__ == "__main__":
    unittest.main()