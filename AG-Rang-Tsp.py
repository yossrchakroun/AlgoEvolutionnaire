import random

# 1. FONCTION FITNESS
def calculer_fitness(individu, matrice_distances):
    """Calcule la distance totale du chemin (plus petit = meilleur)"""
    distance = 0
    for i in range(len(individu) - 1):
        distance += matrice_distances[individu[i]][individu[i + 1]]
    distance += matrice_distances[individu[-1]][individu[0]]  # Retour
    return distance


# 2. SÉLECTION PAR RANG
def selection_rang(population, fitness_scores, nb_parents):
    """
    Sélection par rang où le MEILLEUR (fitness petite) a le RANG le PLUS GRAND
    Pour TSP: petite distance = bon
    Donc: distance minimale → rang maximal → plus de chances
    """
    pop_avec_fitness = list(zip(population, fitness_scores))
    # Trier par fitness CROISSANT (petite distance = meilleur)
    pop_avec_fitness.sort(key=lambda x: x[1])
    pop_triee = [ind for ind, _ in pop_avec_fitness]
    rangs = list(range(1, len(population) + 1))
    parents = random.choices(pop_triee, weights=rangs, k=nb_parents)
    return parents


# 3. CROISEMENTS
def croisement_simple(parent1, parent2):
    """Croisement en 1 point (Order Crossover - OX1)"""
    taille = len(parent1)
    point = random.randint(1, taille - 2)
    enfant = parent1[:point]
    for ville in parent2:
        if ville not in enfant:
            enfant.append(ville)
    return enfant


def croisement_double(parent1, parent2):
    """Croisement en 2 points (Order Crossover - OX2)"""
    taille = len(parent1)
    point1 = random.randint(1, taille - 2)
    point2 = random.randint(point1 + 1, taille - 1)
    enfant = [-1] * taille
    enfant[point1:point2] = parent1[point1:point2]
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
    for i in range(taille):
        if random.random() < 0.5 and parent1[i] not in enfant:
            enfant.append(parent1[i])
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
    (Version uniquement avec sélection par rang)
    """
    nb_villes = len(matrice_distances)

    # Initialisation population
    population = []
    for _ in range(taille_pop):
        individu = list(range(nb_villes))
        random.shuffle(individu)
        population.append(individu)

    meilleur_individu = None
    meilleur_fitness = float('inf')

    # Boucle principale
    for generation in range(nb_generations):
        fitness_scores = [calculer_fitness(ind, matrice_distances) for ind in population]

        # Mettre à jour le meilleur
        min_fitness = min(fitness_scores)
        if min_fitness < meilleur_fitness:
            meilleur_fitness = min_fitness
            meilleur_individu = population[fitness_scores.index(min_fitness)][:]

        # Afficher progression
        if generation % 20 == 0:
            print(f"Génération {generation:3d} | Meilleur: {meilleur_fitness:.2f}")

        # Nouvelle génération
        nouvelle_population = []

        # Élitisme
        indices_meilleurs = sorted(range(len(fitness_scores)), key=lambda i: fitness_scores[i])[:2]
        for i in indices_meilleurs:
            nouvelle_population.append(population[i][:])

        # Sélection, croisement, mutation
        while len(nouvelle_population) < taille_pop:
            parents = selection_rang(population, fitness_scores, 2)
            enfant = croisement(parents[0], parents[1], methode=methode_croisement)
            enfant = mutation(enfant, taux_mutation)
            nouvelle_population.append(enfant)

        population = nouvelle_population

    return meilleur_individu, meilleur_fitness


# 6. TEST AVEC TOUTES LES MÉTHODES DE CROISEMENT
def tester_toutes_methodes():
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

    methodes_croisement = ['simple', 'double', 'uniforme']

    print("ALGORITHME GÉNÉTIQUE - probleme des voyageurs de commerce")

    for croisement in methodes_croisement:
        print(f"\n️  Croisement {croisement}")
        print("-" * 70)
        solution, distance = algorithme_genetique(
            matrice_distances,
            taille_pop=50,
            nb_generations=100,
            taux_mutation=0.1,
            methode_croisement=croisement
        )
        print(f"\n Meilleure solution: {solution}")
        print(f" Distance finale: {distance}\n")


# EXÉCUTION
if __name__ == "__main__":
    tester_toutes_methodes()

