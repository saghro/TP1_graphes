# Travaux Pratiques N°1 - Théorie des graphes

## Problème des aéroports

Ce TP implémente l'analyse d'un graphe représentant un réseau d'aéroports.

## Installation des dépendances

```bash
pip install networkx matplotlib numpy
```

ou

```bash
pip install -r requirements.txt
```

## Exécution

```bash
python TP1_graphes.py
```

## Fonctionnalités implémentées

1. ✅ Création du graphe pour le problème des aéroports (n=6)
2. ✅ Visualisation du graphe avec Matplotlib
3. ✅ Calcul du diamètre du graphe
4. ✅ Calcul du nombre de sommets, arêtes et faces
5. ✅ Calcul du degré total et du degré moyen
6. ✅ Affichage de la courbe de distribution des degrés
7. ✅ Évaluation de la connectivité du graphe
8. ✅ Génération des matrices (adjacence, incidence, Laplacienne)
9. ✅ Calcul de la densité du graphe
10. ✅ Fonction générique pour analyser le graphe pour n sommets

## Fichiers générés

- `graphe_aeroports.png` : Visualisation du graphe
- `distribution_degres.png` : Courbe de distribution des degrés

## Structure du code

- `creer_graphe_aeroports(n)` : Crée un graphe pour n aéroports
- `analyser_graphe_aeroports(n)` : Analyse complète d'un graphe pour n sommets

