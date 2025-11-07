import math
import random

def calcul_energie(etat, matrice_energie):
    energie_totale = 0
    for i in range(len(etat) - 1):
        energie_totale += matrice_energie[etat[i]][etat[i + 1]]
    # Retour à la ville de départ (boucle fermée)
    energie_totale += matrice_energie[etat[-1]][etat[0]]
    return energie_totale


def generer_voisin(etat):
    voisin = etat[:]
    i, j = random.sample(range(len(etat)), 2)
    voisin[i], voisin[j] = voisin[j], voisin[i]
    return voisin


def Recuit_Simule(matrice_energie, temp_initiale=1000, refroid=0.95, iterations=1000):
    nb_villes = len(matrice_energie)
    etat_courant = list(range(nb_villes))
    random.shuffle(etat_courant)

    energie_courante = calcul_energie(etat_courant, matrice_energie)
    meilleur_etat = etat_courant[:]
    meilleure_energie = energie_courante

    temperature = temp_initiale

    for _ in range(iterations):
        # Génération d’un nouvel état (voisin)
        nouvel_etat = generer_voisin(etat_courant)
        energie_nouvelle = calcul_energie(nouvel_etat, matrice_energie)
        delta = energie_nouvelle - energie_courante

        # Critère d’acceptation
        if delta < 0 or random.random() < math.exp(-delta / temperature):
            etat_courant = nouvel_etat
            energie_courante = energie_nouvelle

        # Mise à jour du meilleur état trouvé
        if energie_courante < meilleure_energie:
            meilleur_etat = etat_courant[:]
            meilleure_energie = energie_courante

        # Refroidissement progressif
        temperature *= refroid

    return meilleur_etat, meilleure_energie

matrice_energies = [
    [0, 2, 2, 7, 15, 2, 5, 7, 6, 5],
    [2, 0, 10, 4, 7, 3, 7, 15, 8, 2],
    [2, 10, 0, 8, 4, 3, 3, 4, 2, 3],
    [7, 4, 1, 0, 8, 7, 5, 7, 5, 4],
    [7, 10, 4, 2, 0, 7, 3, 2, 2, 7],
]

meilleur_etat, meilleure_energie = Recuit_Simule(matrice_energies)
print("État final (chemin trouvé) :", meilleur_etat)
print("Énergie minimale atteinte :", meilleure_energie)

