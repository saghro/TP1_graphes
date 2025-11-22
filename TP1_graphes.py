# TP1 - Théorie des graphes
# Problème des aéroports

import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
from collections import Counter

# Question 1 : Créer le graphe pour n=6 aéroports
def creer_graphe_aeroports(n=6):
    # Je crée un graphe simple pour représenter les connexions entre aéroports
    G = nx.Graph()
    
    # Les sommets sont les aéroports
    sommets = []
    for i in range(n):
        sommets.append(f'Aéroport_{i+1}')
    G.add_nodes_from(sommets)
    
    # Pour n=6, j'ai choisi une structure avec un hub central
    # Ça ressemble plus à un vrai réseau aérien comme ça
    if n == 6:
        aretes = [
            ('Aéroport_1', 'Aéroport_2'),
            ('Aéroport_1', 'Aéroport_3'),
            ('Aéroport_1', 'Aéroport_4'),
            ('Aéroport_1', 'Aéroport_5'),
            ('Aéroport_1', 'Aéroport_6'),  # hub central
            ('Aéroport_2', 'Aéroport_3'),
            ('Aéroport_2', 'Aéroport_4'),
            ('Aéroport_3', 'Aéroport_5'),
            ('Aéroport_4', 'Aéroport_6'),
            ('Aéroport_5', 'Aéroport_6'),
        ]
    else:
        # Pour d'autres valeurs de n, je fais un cycle + quelques connexions
        aretes = []
        for i in range(n):
            next_node = (i+1) % n
            aretes.append((f'Aéroport_{i+1}', f'Aéroport_{next_node+1}'))
        
        # Ajouter quelques arêtes en plus pour que ce soit plus connecté
        for i in range(n//2):
            aretes.append((f'Aéroport_{i+1}', f'Aéroport_{i+n//2+1}'))
    
    G.add_edges_from(aretes)
    return G

# Création du graphe
G = creer_graphe_aeroports(6)

print("=" * 70)
print("GRAPHE CRÉÉ - PROBLÈME DES AÉROPORTS (n=6)")
print("=" * 70)
print("Sommets:", list(G.nodes()))
print("Arêtes:", list(G.edges()))
print()

# Question 2 : Visualisation
plt.figure(figsize=(12, 8))

# J'utilise spring_layout pour avoir une belle disposition
pos = nx.spring_layout(G, k=2, iterations=50)

nx.draw(G, pos, with_labels=True, node_color='lightblue', 
        node_size=2000, font_size=10, font_weight='bold',
        edge_color='gray', width=2, alpha=0.7)

plt.title("Graphe du réseau d'aéroports (n=6)", fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig('graphe_aeroports.png', dpi=300, bbox_inches='tight')
print("Graphe sauvegardé dans 'graphe_aeroports.png'")
plt.show()

# Question 3 : Diamètre
if nx.is_connected(G):
    diametre = nx.diameter(G)
    print(f"\n3. DIAMÈTRE: {diametre}")
else:
    print("\n3. Le graphe n'est pas connexe donc pas de diamètre")

# Question 4 : Sommets, arêtes, faces
nb_sommets = G.number_of_nodes()
nb_aretes = G.number_of_edges()

# Pour les faces, il faut que le graphe soit planaire
# Formule d'Euler : F = E - V + 2
est_planaire = nx.is_planar(G)

if est_planaire and nx.is_connected(G):
    nb_faces = nb_aretes - nb_sommets + 2
else:
    nb_faces = "N/A (graphe non planaire ou non connexe)"

print(f"\n4. PROPRIÉTÉS:")
print(f"   Sommets: {nb_sommets}")
print(f"   Arêtes: {nb_aretes}")
print(f"   Faces: {nb_faces}")
print(f"   Planaire: {est_planaire}")

# Question 5 : Degrés
degrees = dict(G.degree())
degre_total = sum(degrees.values())
degre_moyen = degre_total / len(degrees)

print(f"\n5. DEGRÉS:")
print(f"   Degré total: {degre_total}")
print(f"   Degré moyen: {degre_moyen:.2f}")
print("   Détail par sommet:")
for sommet, degre in sorted(degrees.items()):
    print(f"     {sommet}: {degre}")

# Question 6 : Distribution des degrés
plt.figure(figsize=(10, 6))

# Compter combien de sommets ont chaque degré
degre_counts = Counter(degrees.values())
degres = sorted(degre_counts.keys())
frequences = [degre_counts[d] for d in degres]

plt.bar(degres, frequences, color='steelblue', alpha=0.7, edgecolor='black')
plt.xlabel('Degré', fontsize=12, fontweight='bold')
plt.ylabel('Fréquence', fontsize=12, fontweight='bold')
plt.title('Distribution des degrés', fontsize=14, fontweight='bold')
plt.grid(axis='y', alpha=0.3)
plt.xticks(degres)

# Mettre les valeurs sur les barres
for degre, freq in zip(degres, frequences):
    plt.text(degre, freq + 0.05, str(freq), ha='center', va='bottom', fontweight='bold')

plt.tight_layout()
plt.savefig('distribution_degres.png', dpi=300, bbox_inches='tight')
print("\nGraphique de distribution sauvegardé")
plt.show()

# Question 7 : Connectivité
is_connected = nx.is_connected(G)
print(f"\n7. CONNECTIVITÉ:")
print(f"   Connexe: {is_connected}")

if is_connected:
    nb_composantes = nx.number_connected_components(G)
    print(f"   Composantes connexes: {nb_composantes}")
    
    # Clustering moyen
    clustering = nx.average_clustering(G)
    print(f"   Clustering moyen: {clustering:.4f}")
else:
    composantes = list(nx.connected_components(G))
    print(f"   Nombre de composantes: {len(composantes)}")
    for i, comp in enumerate(composantes, 1):
        print(f"     Composante {i}: {comp}")

# Question 8 : Les matrices
print(f"\n8. MATRICES:")

# Matrice d'adjacence
adj_matrix = nx.adjacency_matrix(G).todense()
print(f"\n   a) Matrice d'adjacence ({adj_matrix.shape[0]}x{adj_matrix.shape[1]}):")
print(adj_matrix)

# Matrice d'incidence
inc_matrix = nx.incidence_matrix(G).todense()
print(f"\n   b) Matrice d'incidence ({inc_matrix.shape[0]}x{inc_matrix.shape[1]}):")
print("   (lignes = sommets, colonnes = arêtes)")
print(inc_matrix)

# Matrice Laplacienne
lap_matrix = nx.laplacian_matrix(G).todense()
print(f"\n   c) Matrice Laplacienne ({lap_matrix.shape[0]}x{lap_matrix.shape[1]}):")
print(lap_matrix)

# Question 9 : Densité
density = nx.density(G)
print(f"\n9. DENSITÉ: {density:.4f}")

# Interprétation
print(f"\n   Interprétation:")
print(f"   - Densité actuelle: {density:.4f}")
print(f"   - Densité max (graphe complet): 1.0")
print(f"   - Pourcentage: {density*100:.2f}%")

if density < 0.3:
    interpretation = "Réseau peu dense - Beaucoup d'escales nécessaires"
elif density < 0.6:
    interpretation = "Réseau modéré - Bon compromis coût/accessibilité"
else:
    interpretation = "Réseau très dense - Très accessible mais cher"

print(f"   - {interpretation}")

# Question 10 : Fonction générique
def analyser_graphe_aeroports(n):
    """
    Analyse un graphe d'aéroports pour n sommets
    Retourne un dict avec toutes les propriétés
    """
    G = creer_graphe_aeroports(n)
    
    result = {
        'graphe': G,
        'nb_sommets': G.number_of_nodes(),
        'nb_aretes': G.number_of_edges(),
        'density': nx.density(G),
        'is_connected': nx.is_connected(G),
        'degrees': dict(G.degree()),
    }
    
    # Degré moyen
    degs = result['degrees']
    result['degre_moyen'] = sum(degs.values()) / len(degs)
    
    # Si connexe, on peut calculer diamètre, rayon, etc.
    if result['is_connected']:
        result['diametre'] = nx.diameter(G)
        result['rayon'] = nx.radius(G)
        result['centre'] = nx.center(G)
        result['peripherie'] = nx.periphery(G)
    
    result['is_planar'] = nx.is_planar(G)
    result['clustering'] = nx.average_clustering(G)
    
    # Les matrices
    result['adjacency_matrix'] = nx.adjacency_matrix(G).todense()
    result['incidence_matrix'] = nx.incidence_matrix(G).todense()
    result['laplacian_matrix'] = nx.laplacian_matrix(G).todense()
    
    return result

print(f"\n{'='*70}")
print("10. FONCTION GÉNÉRIQUE - Tests pour différents n")
print("="*70)

# Tester avec plusieurs valeurs
for n_val in [4, 6, 8, 10]:
    print(f"\n--- n = {n_val} ---")
    props = analyser_graphe_aeroports(n_val)
    
    print(f"  Sommets: {props['nb_sommets']}")
    print(f"  Arêtes: {props['nb_aretes']}")
    print(f"  Densité: {props['density']:.4f}")
    print(f"  Connexe: {props['is_connected']}")
    print(f"  Degré moyen: {props['degre_moyen']:.2f}")
    print(f"  Planaire: {props['is_planar']}")
    print(f"  Clustering: {props['clustering']:.4f}")
    
    if props['is_connected']:
        print(f"  Diamètre: {props['diametre']}")
        print(f"  Rayon: {props['rayon']}")

print(f"\n{'='*70}")
print("FIN")
print("="*70)
