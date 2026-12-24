# RoadSign · Détection et reconnaissance de panneaux routiers

**Université Internationale de Rabat · Advanced Computer Vision · Sujet C · 2026–2027**

Malak Bartal · Aymane El Youssi · Zouhaire Eouichak

RoadSign localise les panneaux dans une scène routière avec Faster R-CNN, puis un CNN classe chaque région parmi 43 catégories. Le démonstrateur exporte une image annotée et un JSON contenant les coordonnées et les scores.

[Rapport illustré](docs/RoadSign_UIR.pdf) · [Expériences et résultats](notebooks/01_RoadSign.ipynb) · [Démo Colab](notebooks/02_Demo.ipynb)

![Scène 370 de validation, avant et après détection](resultats/scene-370.png)

Sur cette scène de validation, le modèle propose quatre régions. Deux sont des fausses alertes et deux sont mal classées. Le rapport explique comment le recadrage influence la reconnaissance.

## Lancer la démo

1. Télécharger [02_Demo.ipynb](notebooks/02_Demo.ipynb) et l’importer dans [Google Colab](https://colab.research.google.com/).
2. Placer les poids du projet **base.pt** et **faster.pt** dans `MyDrive/RoadSign/Final_v2/COMPLET/`. Ces fichiers sont exclus du dépôt. Pour les obtenir à partir des données publiques, suivre la section suivante.
3. Exécuter les deux cellules, autoriser Drive, choisir une photo puis cliquer sur **Analyser**. Les boutons permettent d’enregistrer le PNG et le JSON.

L’aide aux triangles rouges ajoute des propositions géométriques. Désactiver cette option pour utiliser le filtrage du rapport. Le prototype est destiné à une démonstration pédagogique.

## Reproduire les expériences

Importer [01_RoadSign.ipynb](notebooks/01_RoadSign.ipynb) dans Colab et sélectionner un GPU. Le notebook utilise Drive pour sauvegarder les poids et les résultats. Les dépendances sont listées dans [requirements.txt](requirements.txt). Colab fournit le module google.colab.

- Les sections 1 à 9 téléchargent [GTSRB](https://sid.erda.dk/public/archives/daaeac0d7ce1152aea9b61d9f1e19370/published-archive.html) et [GTSDB](https://sid.erda.dk/public/archives/ff17dc924eba88d5d01a807357d6614c/published-archive.html). Les jeux de données ne sont pas redistribués.
- Exécuter les sections 1 à 29 en mode COMPLET pour entraîner les modèles. Les fichiers base.pt et faster.pt sont créés dans Drive. Le mode ESSAI réduit les effectifs et ne sert pas aux chiffres publiés. Pour repartir de zéro, utiliser un dossier VERSION distinct et adapter le chemin de la démo.
- La graine est 42. Le notebook conserve les sorties du test officiel. Le paramètre FINAL est remis à False pour éviter une nouvelle évaluation accidentelle. Sur une nouvelle expérience, figer les choix avant toute évaluation finale.
- Pour télécharger les résultats de la configuration originale, copier [export_colab.py](scripts/export_colab.py) dans une cellule Colab. L’archive exclut les fichiers de reprise. Ne pas la committer.

## Résultats

| Mesure | Ensemble | Valeur |
|---|---|---:|
| F1 macro du CNN | GTSRB test | 88,20 % |
| F1 macro de MobileNetV3 | GTSRB test | 73,62 % |
| AP50 de Faster R-CNN | GTSDB test | 87,67 % |
| AP50 de SSDLite | GTSDB test | 15,12 % |
| Rappel de Faster R-CNN à IoU 0,50 | GTSDB test | 85,87 % |
| Latence de la chaîne sur Tesla T4 | Validation | 24,93 ms |
| Taille des deux modèles retenus | Fichiers de poids | 77,81 Mo |

Les mesures de classification et de localisation portent sur des tâches distinctes. Sur les 163 panneaux de validation, 78 sont localisés et correctement classés. Le rappel conjoint atteint donc 47,85 %.

[Courbes de classification](resultats/classification.png) · [Courbes de détection](resultats/detection.png) · [Tableau de recette](resultats/recette.txt) · [Comparaison des détecteurs](resultats/detecteurs.txt) · [CNN par classe](resultats/cnn.txt) · [MobileNet par classe](resultats/mobilenet.txt)

## Soutenance

[PowerPoint de 15 minutes avec notes orales](docs/RoadSign_UIR.pptx) · [Démonstration hors ligne](docs/Scene370.html) · [JSON de la scène 370](resultats/prediction-370.json)

Télécharger le fichier HTML et l’ouvrir dans un navigateur. Il montre une sortie de validation enregistrée, sans exécuter les modèles. Pour analyser une nouvelle photo, utiliser la démo Colab avec les poids.

## Dossier de remise

- [Note de cadrage, 2 pages](docs/Cadrage.pdf) et [dossier de conception, 4 pages](docs/Conception.pdf), reconstitués à partir du travail réalisé.
- [Tableau de conformité EF1 à ENF6](docs/Conformite.md). Les sections citées correspondent au notebook exécuté.
- [Effectifs par classe](resultats/effectifs.csv) extraits de la sortie de la section 4. Le [découpage GTSDB avant audit](resultats/detection.json) a été recalculé avec le code de la section 7 et la graine 42. Ces fichiers ne remplacent pas les partitions originales après contrôle.

### Refaire une expérience sans réutiliser le test

Les poids originaux et le fichier machine.json ne sont pas dans ce dépôt. Les résultats enregistrés restent consultables sans GPU. Pour une nouvelle exécution, créer une copie Colab du notebook et remplacer Final_v2 par une version inédite, par exemple Reproduction_01. Garder FINAL=False. Suivre les sections 1 à 29 en mode COMPLET. Ne pas modifier les sorties publiées. Les nouveaux poids et scores peuvent différer.

Dans la démo, remplacer Final_v2 par le même nom. Vérifier que base.pt et faster.pt proviennent de cette exécution. Dans le script d’export, adapter aussi le chemin source. Décompresser ensuite l’archive dans un dossier COMPLET puis exécuter depuis la racine du dépôt

```bash
python scripts/verifier.py COMPLET
```

Le contrôle vérifie la présence de fichiers et la partition GTSDB. Pour valider la démo, analyser une scène de validation, vérifier la correspondance des boîtes avec le JSON et télécharger les deux sorties. Désactiver l’aide aux triangles pour la comparaison. Conserver les archives Drive hors du dépôt. Vérifier les chemins privés et les éventuels identifiants dans les journaux avant tout partage.
