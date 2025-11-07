import numpy as np
import random

# Paramètres de l'algorithme
N_TACHES = 8  # Nombre de tâches
TAILLE_POP = 20  # Taille de la population
NB_GENERATIONS = 100  # Nombre de générations
TAUX_CROISEMENT = 0.8
TAUX_MUTATION = 0.2

# Données du problème
# Durée d'exécution de chaque tâche
durees = [4, 2, 7, 5, 9, 3, 6, 8]


# Fonction de fitness : minimiser le temps total
def cout(solution):
    total = 0
    cumul = 0
    for t in solution:
        cumul += durees[t]
        total += cumul
    return total


# Génération initiale
def generer_population():
    return [random.sample(range(N_TACHES), N_TACHES) for _ in range(TAILLE_POP)]


# Sélection par RANG
def selection_par_rang(population):
    # Trier les individus selon leur fitness (du meilleur au pire)
    fitness = np.array([cout(ind) for ind in population])
    rangs = np.argsort(np.argsort(fitness))  # classement

    # Plus le rang est petit, plus la proba est grande
    probs = (TAILLE_POP - rangs) / sum(range(1, TAILLE_POP + 1))

    # Sélection roulette sur les probabilités de rang
    parents = []
    for _ in range(2):
        r = random.random()
        cumul = 0
        for i, p in enumerate(probs):
            cumul += p
            if r <= cumul:
                parents.append(population[i])
                break
    return parents[0], parents[1]


# Croisements
def croisement_simple(p1, p2):
    point = random.randint(1, N_TACHES - 2)
    enfant = p1[:point] + [x for x in p2 if x not in p1[:point]]
    return enfant


def croisement_double(p1, p2):
    a, b = sorted(random.sample(range(N_TACHES), 2))
    enfant = [None] * N_TACHES
    enfant[a:b] = p1[a:b]
    pos = b
    for gene in p2:
        if gene not in enfant:
            if pos >= N_TACHES:
                pos = 0
            enfant[pos] = gene
            pos += 1
    return enfant


def croisement_uniforme(p1, p2):
    mask = np.random.randint(0, 2, N_TACHES)
    enfant = []
    for i in range(N_TACHES):
        if mask[i] == 0 and p1[i] not in enfant:
            enfant.append(p1[i])
        elif mask[i] == 1 and p2[i] not in enfant:
            enfant.append(p2[i])
    for t in range(N_TACHES):
        if t not in enfant:
            enfant.append(t)
    return enfant


# Mutation
def mutation(solution):
    if random.random() < TAUX_MUTATION:
        i, j = random.sample(range(N_TACHES), 2)
        solution[i], solution[j] = solution[j], solution[i]
    return solution


# Algorithme principal
def algorithme_genetique():
    population = generer_population()
    meilleur_cout = float('inf')
    meilleure_solution = None
    historique = []

    for g in range(NB_GENERATIONS):
        nouvelle_pop = []
        for _ in range(TAILLE_POP // 2):
            p1, p2 = selection_par_rang(population)

            # Choisir le type de croisement aléatoirement
            type_crois = random.choice(["simple", "double", "uniforme"])
            if random.random() < TAUX_CROISEMENT:
                if type_crois == "simple":
                    e1 = croisement_simple(p1, p2)
                    e2 = croisement_simple(p2, p1)
                elif type_crois == "double":
                    e1 = croisement_double(p1, p2)
                    e2 = croisement_double(p2, p1)
                else:
                    e1 = croisement_uniforme(p1, p2)
                    e2 = croisement_uniforme(p2, p1)
            else:
                e1, e2 = p1[:], p2[:]

            # Mutation
            e1 = mutation(e1)
            e2 = mutation(e2)
            nouvelle_pop.extend([e1, e2])

        population = nouvelle_pop
        meilleurs = min(population, key=cout)
        c = cout(meilleurs)
        historique.append(c)
        if c < meilleur_cout:
            meilleur_cout = c
            meilleure_solution = meilleurs

        print(f"Génération {g + 1} | Meilleur coût = {meilleur_cout}")

    print("\n=== Résultat final ===")
    print("Meilleure solution :", meilleure_solution)
    print("Coût :", meilleur_cout)
    return historique


# Exécution
if __name__ == "__main__":
    historique = algorithme_genetique()

