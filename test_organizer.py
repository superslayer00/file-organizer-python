import io
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

import organizer


class TestOrganizer(unittest.TestCase):
    def setUp(self):
        # Dossier temporaire propre pour chaque test.
        self._tmp = tempfile.TemporaryDirectory()
        self.dossier = Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def creer(self, nom, contenu='x'):
        chemin = self.dossier / nom
        chemin.parent.mkdir(parents=True, exist_ok=True)
        chemin.write_text(contenu, encoding='utf-8')
        return chemin

    def lancer(self, *args, **kwargs):
        sortie = io.StringIO()
        with redirect_stdout(sortie):
            code = organizer.ranger(*args, **kwargs)
        return code, sortie.getvalue()

    def test_range_chaque_fichier_dans_son_dossier(self):
        for nom in ['photo.jpg', 'rapport.pdf', 'budget.xlsx', 'notes.txt', 'script.py']:
            self.creer(nom)

        code, sortie = self.lancer(self.dossier)

        self.assertEqual(code, 0)
        self.assertTrue((self.dossier / 'Images' / 'photo.jpg').is_file())
        self.assertTrue((self.dossier / 'Documents' / 'rapport.pdf').is_file())
        self.assertTrue((self.dossier / 'Documents' / 'notes.txt').is_file())
        self.assertTrue((self.dossier / 'Tableurs' / 'budget.xlsx').is_file())
        self.assertTrue((self.dossier / 'Code' / 'script.py').is_file())
        self.assertIn('5 fichier(s) rangé(s)', sortie)

    def test_fichiers_inconnus_ou_caches_restent_en_place(self):
        inconnu = self.creer('donnees.xyz')
        sans_extension = self.creer('LISEZMOI')
        cache = self.creer('.cache')
        image = self.creer('photo.png')

        code, sortie = self.lancer(self.dossier)

        self.assertEqual(code, 0)
        self.assertTrue(inconnu.is_file())
        self.assertTrue(sans_extension.is_file())
        self.assertTrue(cache.is_file())
        self.assertTrue((self.dossier / 'Images' / 'photo.png').is_file())
        self.assertIn('Ignoré (extension inconnue) : donnees.xyz', sortie)
        self.assertIn('3 ignoré(s)', sortie)

    def test_collision_renomme_sans_ecraser(self):
        self.creer('Images/photo.jpg', contenu='ancienne')
        self.creer('photo.jpg', contenu='nouvelle')

        code, _ = self.lancer(self.dossier)

        self.assertEqual(code, 0)
        self.assertEqual((self.dossier / 'Images' / 'photo.jpg').read_text(), 'ancienne')
        self.assertEqual((self.dossier / 'Images' / 'photo (1).jpg').read_text(), 'nouvelle')
        self.assertFalse((self.dossier / 'photo.jpg').exists())

    def test_simulation_ne_deplace_rien(self):
        self.creer('photo.png')
        self.creer('archive.zip')

        code, sortie = self.lancer(self.dossier, simulation=True)

        self.assertEqual(code, 0)
        self.assertTrue((self.dossier / 'photo.png').is_file())
        self.assertTrue((self.dossier / 'archive.zip').is_file())
        self.assertFalse((self.dossier / 'Images').exists())
        self.assertIn('[simulation] photo.png → Images/photo.png', sortie)
        self.assertIn('[simulation] archive.zip → Archives/archive.zip', sortie)

    def test_dossier_introuvable(self):
        code, sortie = self.lancer(self.dossier / 'absent')
        self.assertEqual(code, 1)
        self.assertIn('Dossier introuvable', sortie)

    def test_ligne_de_commande_simulation(self):
        self.creer('facture.pdf')
        script = Path(organizer.__file__).resolve()

        resultat = subprocess.run(
            [sys.executable, str(script), str(self.dossier), '--simulation'],
            capture_output=True,
            text=True,
        )

        self.assertEqual(resultat.returncode, 0)
        self.assertTrue((self.dossier / 'facture.pdf').is_file())
        self.assertFalse((self.dossier / 'Documents').exists())
        self.assertIn('[simulation] facture.pdf → Documents/facture.pdf', resultat.stdout)


if __name__ == '__main__':
    unittest.main()
