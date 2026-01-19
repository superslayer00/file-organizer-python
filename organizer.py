import os
import shutil

# Le point "." désigne le dossier où se trouve le script
target_dir = "."

extensions = {
    'Mes_Documents': ['.txt', '.pdf', '.docx'],
    'Mes_Images': ['.jpg', '.jpeg', '.png']
}

def trier():
    print("--- Le script vient de démarrer ---")
    fichiers = os.listdir(target_dir)
    print(f"Fichiers trouvés dans le dossier : {fichiers}")

    for filename in fichiers:
        # On ignore le script lui-même et les dossiers
        if filename != "organizer.py" and os.path.isfile(filename):
            name, ext = os.path.splitext(filename)
            ext = ext.lower()
            
            trouve = False
            for folder, exts in extensions.items():
                if ext in exts:
                    if not os.path.exists(folder):
                        os.makedirs(folder)
                    shutil.move(filename, os.path.join(folder, filename))
                    print(f"SUCCÈS : {filename} déplacé vers {folder}")
                    trouve = True
            
            if not trouve:
                print(f"INFO : Le fichier {filename} n'a pas été trié (extension {ext} non gérée)")

    print("--- Fin du script ---")

if __name__ == "__main__":
    trier()