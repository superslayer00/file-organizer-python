# Organiseur de fichiers

Petit script Python qui range un dossier encombré, comme le dossier Téléchargements, dans des sous-dossiers par type de fichier. Court, sans dépendance, utile tous les jours.

## Catégories

| Sous-dossier | Extensions |
| --- | --- |
| Images | jpg, jpeg, png, gif, webp, svg, bmp, heic |
| Documents | pdf, doc, docx, odt, txt, rtf, md |
| Tableurs | xls, xlsx, csv, ods |
| Présentations | ppt, pptx, odp |
| Audio | mp3, wav, flac, ogg, m4a |
| Vidéo | mp4, mov, avi, mkv, webm |
| Archives | zip, rar, 7z, tar, gz |
| Code | py, js, ts, html, css, php, json, xml, sql |

## Utilisation

```bash
# Ranger le dossier courant
python3 organizer.py

# Ranger un dossier précis
python3 organizer.py ~/Downloads

# Voir ce qui serait fait, sans rien déplacer
python3 organizer.py ~/Downloads --simulation
```

Exemple de sortie :

```
facture.pdf → Documents/facture.pdf
photo.png → Images/photo.png
photo.png → Images/photo (1).png
Ignoré (extension inconnue) : donnees.xyz
Terminé : 3 fichier(s) rangé(s), 1 ignoré(s).
```

## Sécurité

- Ne supprime rien et n'écrase rien : si un fichier du même nom existe déjà, il est renommé `photo (1).png`, puis `photo (2).png`, etc.
- Laisse en place les fichiers d'extension inconnue, les fichiers sans extension et les fichiers cachés (qui commencent par un point).
- Ne touche pas aux sous-dossiers existants, ni au script lui-même.
- `--simulation` affiche les déplacements prévus sans rien déplacer.

## Structure

```
organizer.py        # le script
test_organizer.py   # les tests (unittest)
```

Le mapping extension → dossier se trouve dans le dictionnaire `CATEGORIES` en haut de `organizer.py`. Pour ajouter un type de fichier, il suffit d'ajouter une extension dans la bonne liste.

## Tests

```bash
python3 -m unittest -v
```

Les tests créent un dossier temporaire et vérifient le rangement, les fichiers ignorés, le renommage en cas de doublon et le mode simulation. Aucun fichier réel n'est touché.
