# This is a sample Python script.

# Press Maj+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.

import pandas as pd
print("Le bon main.py est chargé")
def calcul_anova(data):

    # =========================
    # MOYENNES
    # =========================
    moyenne_gen = data["Rendement"].mean()

    moyenne_fer = data.groupby("Ferme")["Rendement"].mean()

    moyenne_parc = data.groupby(["Ferme", "Parcelle"])["Rendement"].mean()

    # =========================
    # SST
    # =========================
    SST = ((data["Rendement"] - moyenne_gen) ** 2).sum()

    # =========================
    # SSA (Ferme)
    # =========================
    SSA = 0
    for ferme, groupe in data.groupby("Ferme"):
        moyenne = groupe["Rendement"].mean()
        n = len(groupe)
        SSA += n * (moyenne - moyenne_gen) ** 2

    # =========================
    # SSB (Parcelle dans Ferme)
    # =========================
    SSB = 0
    for ferme, groupe_ferme in data.groupby("Ferme"):
        moyenne_fer = groupe_ferme["Rendement"].mean()

        for parcelle, groupe_parc in groupe_ferme.groupby("Parcelle"):
            moyenne_parc = groupe_parc["Rendement"].mean()
            n = len(groupe_parc)

            SSB += n * (moyenne_parc - moyenne_fer) ** 2

    # =========================
    # SSE
    # =========================
    SSE = SST - SSA - SSB

    # =========================
    # DEGRES DE LIBERTÉ
    # =========================
    a = data["Ferme"].nunique()
    b = data["Parcelle"].nunique()
    N = len(data)

    dl_A = a - 1
    dl_B = b - a
    dl_E = N - b
    dl_T = N - 1

    # =========================
    # CARRÉS MOYENS
    # =========================
    CMA = SSA / dl_A
    CMB = SSB / dl_B
    CME = SSE / dl_E

    # =========================
    # FISHER
    # =========================
    FA = CMA / CMB
    FB = CMB / CME

    # =========================
    # RESULTAT STRUCTURÉ
    # =========================
    return {
        "moyenne_generale": moyenne_gen,
        "SST": SST,
        "SSA": SSA,
        "SSB": SSB,
        "SSE": SSE,
        "dl_A": dl_A,
        "dl_B": dl_B,
        "dl_E": dl_E,
        "dl_T": dl_T,
        "CMA": CMA,
        "CMB": CMB,
        "CME": CME,
        "FA": FA,
        "FB": FB,
        "moyenne_fer": moyenne_fer,
        "moyenne_parc": moyenne_parc
    }

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
