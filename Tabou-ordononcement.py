import random


# 1 FONCTION D'ÉVALUATION
def calculer_cout(ordonnancement, durees):
    """
    Calcule le makespan (temps total d'exécution)
    """
    temps_total = 0
    for tache in ordonnancement:
        temps_total += durees[tache]
    return temps_total


# 2 GÉNÉRATION DES VOISINS
def generer_voisins(solution):
    """
    Génère tous les voisins possibles en échangeant deux tâches
    """
    voisins = []
    for i in range(len(solution)):
        for j in range(i + 1, len(solution)):
            voisin = solution[:]
            voisin[i], voisin[j] = voisin[j], voisin[i]
            voisins.append((voisin, (i, j)))  # on garde le mouvement
    return voisins


# 3 ALGORITHME TABOU
def tabou_ordonancement(durees,
                        taille_tabou=5,
                        nb_iterations=100):
    """
    Algorithme Tabou pour le problème d'ordonnancement des tâches
    """

    # Initialisation : solution aléatoire
    nb_taches = len(durees)
    solution_courante = list(range(nb_taches))
    random.shuffle(solution_courante)
    cout_courant = calculer_cout(solution_courante, durees)

    meilleur_solution = solution_courante[:]
    meilleur_cout = cout_courant

    liste_tabou = []

    print(f"Solution initiale : {solution_courante}, coût = {cout_courant}")

    # Boucle principale
    for iteration in range(nb_iterations):
        voisins = generer_voisins(solution_courante)

        meilleur_voisin = None
        meilleur_cout_voisin = float('inf')
        meilleur_mouvement = None

        for voisin, mouvement in voisins:
            cout_voisin = calculer_cout(voisin, durees)

            # Vérifier si mouvement tabou
            if mouvement in liste_tabou and cout_voisin >= meilleur_cout:
                continue  # ignorer s’il n’améliore pas

            # Choisir le meilleur voisin admissible
            if cout_voisin < meilleur_cout_voisin:
                meilleur_voisin = voisin
                meilleur_cout_voisin = cout_voisin
                meilleur_mouvement = mouvement

        # Mise à jour solution courante
        solution_courante = meilleur_voisin
        cout_courant = meilleur_cout_voisin

        # Mise à jour meilleur global
        if cout_courant < meilleur_cout:
            meilleur_cout = cout_courant
            meilleur_solution = solution_courante[:]

        # Mise à jour de la liste tabou
        liste_tabou.append(meilleur_mouvement)
        if len(liste_tabou) > taille_tabou:
            liste_tabou.pop(0)

        print(f"Iter {iteration + 1:3d} | Solution: {solution_courante} | Coût: {cout_courant}")

    print("\n=== Résultat final ===")
    print(f"Meilleure solution trouvée : {meilleur_solution}")
    print(f"Coût final : {meilleur_cout}")

    return meilleur_solution, meilleur_cout


# 4TEST
if __name__ == "__main__":
    # Exemple : 8 tâches avec des durées différentes
    durees = [5, 8, 3, 6, 2, 9, 4, 7]

    meilleure_solution, meilleur_cout = tabou_ordonancement(
        durees,
        taille_tabou=7,
        nb_iterations=50
    )

