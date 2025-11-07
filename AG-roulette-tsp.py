import random


# 1. FONCTION FITNESS
def calculer_fitness(individu, matrice_distances):
    """Calcule la distance totale du chemin (plus petit = meilleur)"""
    distance = 0
    for i in range(len(individu) - 1):
        distance += matrice_distances[individu[i]][individu[i + 1]]
    distance += matrice_distances[individu[-1]][individu[0]]  # Retour
    return distance


# 2. SÉLECTION PAR ROULETTE

def selection_roulette(population, fitness_scores, nb_parents):
    """Sélection proportionnelle au fitness (inversé car distance)"""
    # Inverser les fitness (petite distance = bon)
    fitness_inverses = [1.0 / (f + 1) for f in fitness_scores]
    total = sum(fitness_inverses)

    parents = random.choices(population, weights=fitness_inverses, k=nb_parents)
    return parents


# 3. CROISEMENTS

def croisement_simple(parent1, parent2):
    """Croisement en 1 point (Order Crossover - OX1)"""
    taille = len(parent1)
    point = random.randint(1, taille - 2)

    # Prendre le début de parent1
    enfant = parent1[:point]

    # Ajouter les villes manquantes dans l'ordre de parent2
    for ville in parent2:
        if ville not in enfant:
            enfant.append(ville)

    return enfant


def croisement_double(parent1, parent2):
    """Croisement en 2 points (Order Crossover - OX2)"""
    taille = len(parent1)
    point1 = random.randint(1, taille - 2)
    point2 = random.randint(point1 + 1, taille - 1)

    # Prendre le segment du milieu de parent1
    enfant = [-1] * taille
    enfant[point1:point2] = parent1[point1:point2]

    # Remplir avec parent2
    pos = point2
    for ville in parent2[point2:] + parent2[:point2]:
        if ville not in enfant:
            enfant[pos % taille] = ville
            pos += 1

    return enfant


def croisement_uniforme(parent1, parent2):
    """Croisement uniforme (50% de chaque parent)"""
    taille = len(parent1)
    enfant = []

    # Choisir aléatoirement des villes de parent1
    for i in range(taille):
        if random.random() < 0.5 and parent1[i] not in enfant:
            enfant.append(parent1[i])

    # Compléter avec parent2
    for ville in parent2:
        if ville not in enfant:
            enfant.append(ville)

    return enfant


def croisement(parent1, parent2, methode='simple'):
    """Applique le croisement selon la méthode choisie"""
    if methode == 'simple':
        return croisement_simple(parent1, parent2)
    elif methode == 'double':
        return croisement_double(parent1, parent2)
    elif methode == 'uniforme':
        return croisement_uniforme(parent1, parent2)
    else:
        return croisement_simple(parent1, parent2)


# 4. MUTATION

def mutation(individu, taux_mutation=0.1):
    """Échange 2 villes aléatoirement"""
    if random.random() < taux_mutation:
        i, j = random.sample(range(len(individu)), 2)
        individu[i], individu[j] = individu[j], individu[i]
    return individu


# 5. ALGORITHME GÉNÉTIQUE PRINCIPAL
def algorithme_genetique(matrice_distances,
                         taille_pop=50,
                         nb_generations=100,
                         taux_mutation=0.1,
                         methode_croisement='simple'):
    """
    Algorithme Génétique pour le TSP

    Args:
        matrice_distances: Matrice des distances
        taille_pop: Taille de la population
        nb_generations: Nombre de générations
        taux_mutation: Probabilité de mutation
        methode_croisement: 'simple', 'double', ou 'uniforme'
    """

    nb_villes = len(matrice_distances)

    # ÉTAPE 1: Initialisation de la population
    population = []
    for _ in range(taille_pop):
        individu = list(range(nb_villes))
        random.shuffle(individu)
        population.append(individu)

    # Meilleure solution globale
    meilleur_individu = None
    meilleur_fitness = float('inf')

    # BOUCLE PRINCIPALE
    for generation in range(nb_generations):

        # ÉTAPE 2: Évaluation (calcul fitness)
        fitness_scores = [calculer_fitness(ind, matrice_distances) for ind in population]

        # Mettre à jour le meilleur
        min_fitness = min(fitness_scores)
        if min_fitness < meilleur_fitness:
            meilleur_fitness = min_fitness
            meilleur_individu = population[fitness_scores.index(min_fitness)][:]

        # Afficher progression
        if generation % 20 == 0:
            print(f"Génération {generation:3d} | Meilleur: {meilleur_fitness:.2f}")

        # ÉTAPE 3: Nouvelle génération
        nouvelle_population = []

        # Élitisme : garder les 2 meilleurs
        indices_meilleurs = sorted(range(len(fitness_scores)), key=lambda i: fitness_scores[i])[:2]
        for i in indices_meilleurs:
            nouvelle_population.append(population[i][:])

        # ÉTAPE 4: Sélection + Croisement + Mutation
        while len(nouvelle_population) < taille_pop:
            # Sélection par roulette
            parents = selection_roulette(population, fitness_scores, 2)
            # Croisement
            enfant = croisement(parents[0], parents[1], methode=methode_croisement)
            # Mutation
            enfant = mutation(enfant, taux_mutation)
            nouvelle_population.append(enfant)
        # Remplacement
        population = nouvelle_population
    return meilleur_individu, meilleur_fitness


# 6. TEST AVEC LES 3 MÉTHODES
def tester_toutes_methodes():
    """Compare les 3 méthodes de croisement"""
    matrice_distances = [
        [0, 2, 2, 7, 15, 2, 5, 7, 6, 5],
        [2, 0, 10, 4, 7, 3, 7, 15, 8, 2],
        [2, 10, 0, 8, 4, 3, 3, 4, 2, 3],
        [7, 4, 1, 0, 8, 7, 5, 7, 5, 4],
        [15, 7, 4, 8, 0, 7, 3, 2, 2, 7],
        [2, 3, 3, 7, 7, 0, 4, 5, 4, 3],
        [5, 7, 3, 5, 3, 4, 0, 3, 3, 4],
        [7, 15, 4, 7, 2, 5, 3, 0, 2, 5],
        [6, 8, 2, 5, 2, 4, 3, 2, 0, 3],
        [5, 2, 3, 4, 7, 3, 4, 5, 3, 0]
    ]

    methodes = ['simple', 'double', 'uniforme']
    print("ALGORITHME GÉNÉTIQUE - probleme des voyageurs de commerce")
    for methode in methodes:
        print(f"\nCROISEMENT {methode.upper()}")

        solution, distance = algorithme_genetique(
            matrice_distances,
            taille_pop=50,
            nb_generations=100,
            taux_mutation=0.1,
            methode_croisement=methode
        )
        print(f"\n Meilleure solution: {solution}")
        print(f" Distance finale: {distance}")
        print()


# EXÉCUTION
if __name__ == "__main__":
    tester_toutes_methodes()
