import random
import numpy as np

# PARAMÈTRES DE L'ALGORITHME
N_TACHES = 10                  # nombre de tâches
TAILLE_POP = 20                # taille de la population
NB_GENERATIONS = 100           # nombre de générations
TAUX_CROISEMENT = 0.8
TAUX_MUTATION = 0.2

# FONCTION D'ÉVALUATION
def cout(solution, temps_taches):
    """Calcule le makespan total (somme des durées)"""
    return sum([temps_taches[i] for i in solution])

# INITIALISATION
def initialiser_population(n, taille_pop):
    """Crée une population aléatoire de permutations"""
    population = []
    for _ in range(taille_pop):
        individu = list(range(n))
        random.shuffle(individu)
        population.append(individu)
    return population

# SÉLECTION PAR ROULETTE
def selection_roulette(population, temps_taches):
    """Sélectionne un individu par la méthode de la roulette"""
    couts = np.array([1 / cout(ind, temps_taches) for ind in population])  # fitness = 1 / coût
    proba = couts / couts.sum()
    return population[np.random.choice(len(population), p=proba)]

# MÉTHODES DE CROISEMENT
def croisement_simple(p1, p2):
    """Croisement à un point"""
    point = random.randint(1, len(p1) - 2)
    enfant = p1[:point] + [gene for gene in p2 if gene not in p1[:point]]
    return enfant

def croisement_double(p1, p2):
    """Croisement à deux points"""
    a, b = sorted(random.sample(range(len(p1)), 2))
    enfant = [-1]*len(p1)
    enfant[a:b] = p1[a:b]
    pos = b
    for gene in p2:
        if gene not in enfant:
            if pos >= len(p1): pos = 0
            enfant[pos] = gene
            pos += 1
    return enfant

def croisement_uniforme(p1, p2):
    """Croisement uniforme"""
    masque = [random.randint(0, 1) for _ in range(len(p1))]
    enfant = []
    for i in range(len(p1)):
        if masque[i] == 0 and p1[i] not in enfant:
            enfant.append(p1[i])
        elif masque[i] == 1 and p2[i] not in enfant:
            enfant.append(p2[i])
    # compléter avec les gènes manquants
    for g in p1:
        if g not in enfant:
            enfant.append(g)
    return enfant

# MUTATION
def mutation(individu):
    """Échange de deux gènes aléatoires"""
    a, b = random.sample(range(len(individu)), 2)
    individu[a], individu[b] = individu[b], individu[a]
    return individu

# ALGORITHME GÉNÉTIQUE
def algorithme_genetique(temps_taches, type_croisement="simple"):
    population = initialiser_population(len(temps_taches), TAILLE_POP)
    meilleur = min(population, key=lambda x: cout(x, temps_taches))
    historique = []

    for gen in range(NB_GENERATIONS):
        nouvelle_pop = []

        for _ in range(TAILLE_POP):
            # Sélection
            p1 = selection_roulette(population, temps_taches)
            p2 = selection_roulette(population, temps_taches)

            # Croisement
            if random.random() < TAUX_CROISEMENT:
                if type_croisement == "simple":
                    enfant = croisement_simple(p1, p2)
                elif type_croisement == "double":
                    enfant = croisement_double(p1, p2)
                else:
                    enfant = croisement_uniforme(p1, p2)
            else:
                enfant = p1[:]

            # Mutation
            if random.random() < TAUX_MUTATION:
                enfant = mutation(enfant)

            nouvelle_pop.append(enfant)

        # Remplacer l'ancienne population
        population = nouvelle_pop

        # Mettre à jour le meilleur
        meilleur_gen = min(population, key=lambda x: cout(x, temps_taches))
        if cout(meilleur_gen, temps_taches) < cout(meilleur, temps_taches):
            meilleur = meilleur_gen

        historique.append(cout(meilleur, temps_taches))
        print(f"Génération {gen+1} : meilleur coût = {cout(meilleur, temps_taches)}")

    return meilleur, cout(meilleur, temps_taches), historique

# TEST
if __name__ == "__main__":
    duree = [random.randint(1, 10) for _ in range(N_TACHES)]
    print("Durées des tâches :", duree)

    for methode in ["simple", "double", "uniforme"]:
        print("\n=== Croisement", methode.upper(), "===")
        best, cost, hist = algorithme_genetique(duree, methode)
        print("Meilleure solution :", best)
        print("Coût =", cost)

