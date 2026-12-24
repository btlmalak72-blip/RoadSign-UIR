# Recette RoadSign

Les sections renvoient à [l’expérience exécutée](../notebooks/01_RoadSign.ipynb). Les mesures décrivent la configuration du rapport.

| ID | Critère ou cible | Constat | Statut | Preuve |
|---|---|---|---|---|
| EF1 | Découpage rejouable et contrôle des boîtes | 480/120/300 scènes, 1 doublon retiré, 94 scènes de développement sans boîte. Liste GTSRB originale à récupérer | Partiel | §3 à 9, [effectifs](../resultats/effectifs.csv) |
| EF2 | Deux classifieurs, métriques par classe | 43 classes, F1 macro de 88,20 % et 73,62 % | Atteint | [CNN](../resultats/cnn.txt), [MobileNet](../resultats/mobilenet.txt) |
| EF3 | Deux familles sur le même test | SSDLite et Faster R-CNN, AP50 de 15,12 % et 87,67 % | Atteint | [Mesures](../resultats/detecteurs.txt) |
| EF4 | Position, classe et scores par panneau en JSON | Seuil de confiance 0,7 et NMS 0,3 choisis sur validation | Atteint | §25 à 27 |
| EF5 | Montrer entrée, annotations et JSON | Interface et sortie enregistrée, exécution autonome en attente des poids | Partiel | [Démo](../notebooks/02_Demo.ipynb), §27 |
| ENF1 | AP50 ≥ 70 %, rappel ≥ 80 %, F1 macro ≥ 90 % | 87,67 %, 85,87 % et 88,20 %. Rappel conjoint sur validation de 47,85 % | Partiel | §28 et 30, [recette](../resultats/recette.txt) |
| ENF2 | Chaîne ≤ 100 ms/image | 24,93 ms sur T4 après 10 passages de chauffe, hors lecture et export | Atteint | §29 |
| ENF3 | Poids ≤ 50 Mo | 77,81 Mo pour 19 376 000 paramètres | Non atteint | §26 et 29 |
| ENF4 | Mesurer le rappel par taille | Rappel moyen de 36,87 %, 68,35 % et 81,11 % des petits aux grands | Atteint | §30, rapport p. 9 |
| ENF5 | Sélection sur validation, une évaluation finale | Choix enregistrés et test désactivé par défaut. Historique complet non vérifiable | Partiel | §25, 26 et 30 |
| ENF6 | Livrer configurations, versions, poids et partitions | Graine 42 et configuration disponibles. Poids, environnement complet et fichiers originaux manquants | Partiel | [Procédure](../README.md) |

Le rappel de localisation ignore la classe. Le rappel conjoint exige une boîte correcte et le bon type de panneau. Les deux scores concernent des ensembles différents.
