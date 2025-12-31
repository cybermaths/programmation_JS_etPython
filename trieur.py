#!/usr/bin/env python3

import os
from colorama import Fore, Style, init

# Initialise les couleurs pour le terminal Ubuntu
init()

dossier_cible = "."

print(f"\n{Fore.CYAN}{Style.BRIGHT}Analyse du dossier : {os.path.abspath(dossier_cible)}{Style.RESET_ALL}\n")

# Lister les fichiers
for nom in os.listdir(dossier_cible):
    # Créer le chemin complet vers le fichier
    chemin = os.path.join(dossier_cible, nom)
    
    if os.path.isdir(chemin):
        # Dossiers en Bleu
        print(f"{Fore.BLUE}{Style.BRIGHT}[DOSSIER]{Style.RESET_ALL} {nom}")
    else:
        # Fichiers en Jaune, taille en Ko
        taille = os.path.getsize(chemin) / 1024
        print(f"{Fore.YELLOW}[FICHIER]{Style.RESET_ALL} {nom} {Fore.WHITE}({taille:.2f} Ko)")
