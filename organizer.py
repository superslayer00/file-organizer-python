"""Range un dossier encombré dans des sous-dossiers, selon l'extension des fichiers.

Usage :
    python3 organizer.py [dossier] [--simulation]
"""

import shutil
import sys
from pathlib import Path

CATEGORIES = {
    'Images': ['.jpg', '.jpeg', '.png', '.gif', '.webp', '.svg', '.bmp', '.heic'],
    'Documents': ['.pdf', '.doc', '.docx', '.odt', '.txt', '.rtf', '.md'],
    'Tableurs': ['.xls', '.xlsx', '.csv', '.ods'],
    'Présentations': ['.ppt', '.pptx', '.odp'],
    'Audio': ['.mp3', '.wav', '.flac', '.ogg', '.m4a'],
    'Vidéo': ['.mp4', '.mov', '.avi', '.mkv', '.webm'],
    'Archives': ['.zip', '.rar', '.7z', '.tar', '.gz'],
    'Code': ['.py', '.js', '.ts', '.html', '.css', '.php', '.json', '.xml', '.sql'],
}

# Table inversée : extension -> nom du sous-dossier.
EXTENSIONS = {ext: dossier for dossier, exts in CATEGORIES.items() for ext in exts}


def dossier_pour(extension):
    """Renvoie le sous-dossier prévu pour une extension, ou None si elle est inconnue."""
    return EXTENSIONS.get(extension.lower())


def dossier_libre(dossier, nom):
    """Renvoie un chemin libre dans 'dossier' : 'nom (1).ext' si 'nom' existe déjà."""
    cible = dossier / nom
    numero = 1
    while cible.exists():
        radical = Path(nom).stem
        suffixe = Path(nom).suffix
        cible = dossier / f'{radical} ({numero}){suffixe}'
        numero += 1
    return cible


def ranger(dossier, simulation=False):
    """Range les fichiers de 'dossier'. Renvoie 0 si tout va bien, 1 sinon."""
    dossier = Path(dossier)
    if not dossier.is_dir():
        print(f'Dossier introuvable : {dossier}')
        return 1

    script = Path(__file__).resolve()
    ranges = 0
    ignores = 0

    for fichier in sorted(dossier.iterdir()):
        if not fichier.is_file():
            continue
        # Fichiers cachés et script lui-même : on n'y touche pas.
        if fichier.name.startswith('.') or fichier.resolve() == script:
            ignores += 1
            continue

        nom_dossier = dossier_pour(fichier.suffix)
        if nom_dossier is None:
            print(f'Ignoré (extension inconnue) : {fichier.name}')
            ignores += 1
            continue

        dossier_cible = dossier / nom_dossier
        cible = dossier_libre(dossier_cible, fichier.name)

        if simulation:
            print(f'[simulation] {fichier.name} → {nom_dossier}/{cible.name}')
        else:
            dossier_cible.mkdir(exist_ok=True)
            shutil.move(str(fichier), str(cible))
            print(f'{fichier.name} → {nom_dossier}/{cible.name}')
        ranges += 1

    if simulation:
        print(f'Simulation : {ranges} fichier(s) à ranger, {ignores} ignoré(s). Rien n\'a été déplacé.')
    else:
        print(f'Terminé : {ranges} fichier(s) rangé(s), {ignores} ignoré(s).')
    return 0


def main():
    args = sys.argv[1:]
    simulation = '--simulation' in args
    args = [a for a in args if a != '--simulation']

    if len(args) > 1 or (args and args[0].startswith('-')):
        print('Usage : python3 organizer.py [dossier] [--simulation]')
        return 1

    dossier = args[0] if args else '.'
    return ranger(dossier, simulation)


if __name__ == '__main__':
    sys.exit(main())
