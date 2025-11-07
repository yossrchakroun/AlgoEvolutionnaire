import random
from collections import deque


def calculer_distance_totale(solution, matrice_distances):
    """Calcule la distance totale du chemin"""
    distance = 0
    for i in range(len(solution) - 1):
        distance += matrice_distances[solution[i]][solution[i + 1]]
    # Retour à la ville de départ
    distance += matrice_distances[solution[-1]][solution[0]]
    return distance


def generer_voisins(solution):
    """Génère tous les voisins en échangeant 2 villes"""
    voisins = []
    for i in range(len(solution)):
        for j in range(i + 1, len(solution)):
            voisin = solution[:]
            voisin[i], voisin[j] = voisin[j], voisin[i]
            voisins.append(voisin)
    return voisins


def tabu_search(matrice_distances, nombre_iterations, taille_tabu):
    """Recherche Tabou pour le problème du voyageur de commerce"""

    # Initialisation : solution aléatoire
    nb_villes = len(matrice_distances)
    solution_actuelle = list(range(nb_villes))
    random.shuffle(solution_actuelle)

    # Meilleure solution trouvée
    meilleure_solution = solution_actuelle[:]
    meilleure_distance = calculer_distance_totale(solution_actuelle, matrice_distances)

    # Liste tabou (garde les derniers mouvements)
    tabu_list = deque(maxlen=taille_tabu)

    # Boucle principale
    for iteration in range(nombre_iterations):
        # Générer tous les voisins
        voisins = generer_voisins(solution_actuelle)

        # Filtrer les voisins NON tabou
        voisins = [v for v in voisins if v not in tabu_list]

        # Si plus de voisins disponibles, arrêter
        if not voisins:
            break

        # Choisir le MEILLEUR voisin
        solution_actuelle = min(voisins,
                                key=lambda x: calculer_distance_totale(x, matrice_distances))
        distance_actuelle = calculer_distance_totale(solution_actuelle, matrice_distances)

        # Ajouter à la liste tabou
        tabu_list.append(solution_actuelle)

        # Mettre à jour la meilleure solution
        if distance_actuelle < meilleure_distance:
            meilleure_solution = solution_actuelle[:]
            meilleure_distance = distance_actuelle

    return meilleure_solution, meilleure_distance


# EXEMPLE D'UTILISATION

matrice_distances = [
    [0, 2, 2, 7, 15, 2, 5, 7, 6, 5],
    [2, 0, 10, 4, 7, 3, 7, 15, 8, 2],
    [2, 10, 0, 8, 4, 3, 3, 4, 2, 3],
    [7, 4, 1, 0, 8, 7, 5, 7, 5, 4],
    [7, 10, 4, 2, 0, 7, 3, 2, 2, 7],
]

nombre_iterations = 1000
taille_tabu = 50

meilleure_solution, meilleure_distance = tabu_search(
    matrice_distances,
    nombre_iterations,
    taille_tabu
)

print("Meilleure solution trouvée (Tabu Search):", meilleure_solution)
print("Distance minimale:", meilleure_distance)
