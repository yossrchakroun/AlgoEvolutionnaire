import random
import math

# 1 FONCTION D'ÉVALUATION
def calculer_cout(ordonnancement, durees):
    """
    Calcule le makespan (temps total d'exécution)
    """
    temps_total = 0
    for tache in ordonnancement:
        temps_total += durees[tache]
    return temps_total


# 2 GÉNÉRATION D'UN VOISIN
def generer_voisin(solution):
    """
    Crée un voisin en échangeant deux tâches au hasard
    """
    voisin = solution[:]
    i, j = random.sample(range(len(solution)), 2)
    voisin[i], voisin[j] = voisin[j], voisin[i]
    return voisin


# 3 RECUIT SIMULÉ
def recuit_simule(durees,
                  temperature_initiale=100,
                  temperature_finale=1e-3,
                  facteur_refroidissement=0.95,
                  nb_iterations_par_temp=50):
    """
    Algorithme du Recuit Simulé pour l'ordonnancement des tâches
    """

    # Initialisation
    nb_taches = len(durees)
    solution_courante = list(range(nb_taches))
    random.shuffle(solution_courante)
    cout_courant = calculer_cout(solution_courante, durees)

    meilleur_solution = solution_courante[:]
    meilleur_cout = cout_courant

    temperature = temperature_initiale

    print(f"Solution initiale : {solution_courante}, coût = {cout_courant}")

    # Boucle principale
    iteration = 0
    while temperature > temperature_finale:
        for _ in range(nb_iterations_par_temp):
            # Générer voisin
            voisin = generer_voisin(solution_courante)
            cout_voisin = calculer_cout(voisin, durees)

            # Calcul de la différence de coût
            delta = cout_voisin - cout_courant

            # Décision d'acceptation
            if delta < 0 or random.random() < math.exp(-delta / temperature):
                solution_courante = voisin
                cout_courant = cout_voisin

                # Mise à jour du meilleur global
                if cout_courant < meilleur_cout:
                    meilleur_cout = cout_courant
                    meilleur_solution = solution_courante[:]

        iteration += 1
        print(f"Iter {iteration:3d} | Température = {temperature:.4f} | Meilleur coût = {meilleur_cout}")

        # Refroidissement
        temperature *= facteur_refroidissement

    print("\n=== Résultat final ===")
    print(f"Meilleure solution trouvée : {meilleur_solution}")
    print(f"Coût final : {meilleur_cout}")

    return meilleur_solution, meilleur_cout


# 4 TEST
if __name__ == "__main__":
    # Exemple : 8 tâches avec des durées différentes
    durees = [5, 8, 3, 6, 2, 9, 4, 7]

    meilleure_solution, meilleur_cout = recuit_simule(
        durees,
        temperature_initiale=100,
        temperature_finale=0.001,
        facteur_refroidissement=0.90,
        nb_iterations_par_temp=50
    )

