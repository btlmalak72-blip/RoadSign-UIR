from google.colab import drive, files
from pathlib import Path
import zipfile

drive.mount('/content/drive')

source = Path(
    "/content/drive/MyDrive/RoadSign/Final_v2/COMPLET"
)

destination = "/content/RoadSign_Livrables.zip"

if source.exists():
    with zipfile.ZipFile(
        destination, "w", zipfile.ZIP_DEFLATED
    ) as archive:

        for fichier in source.rglob("*"):
            if fichier.is_file():

                # Exclure les fichiers de reprise
                if fichier.name.endswith("-reprise.pt"):
                    continue

                if fichier.name.endswith(".tmp"):
                    continue

                archive.write(
                    fichier,
                    fichier.relative_to(source)
                )

                print("✅", fichier.name)

    print("✅ Archive créée avec succès")
    files.download(destination)

else:
    print("❌ Dossier COMPLET introuvable")
