import os
from math import *
import random

mots = [] #liste de mots

#récupération des mots dans le fichier mots.txt
with open("mots.txt", "r") as file:
    for i in file:
        mots.append(i.strip())
n = 0 # compteur d'erreurs
mot = mots[random.randint(0, len(mots)-1)] #sélection du mot par l'ordinateur
#dessins du pendu
hanged = ["""""","""_____""",
"""|
|
|
|
|
|
|_____""",
"""|-----
|
|
|
|
|
|_____""",
"""|-----
|     |
|
|
|
|
|_____""",
"""|-----
|     |
|     O
|
|
|
|_____""",
"""|-----
|     |
|     O
|     |
|
|
|_____""",
"""|-----
|     |
|     O
|    -|
|
|
|_____""",
"""|-----
|     |
|     O
|    -|-
|
|
|_____""",
"""|-----
|     |
|     O
|    -|-
|    /
|
|_____""",
"""|-----
|     |
|     O
|    -|-
|    / \\
|
|_____"""]
one_shot=0 #variable si le mot est trouvé d'un coup
wrongs = [] #liste contenant les erreurs de l'utilisateur
secret_word = [] #mot choisi camouflé
#transforation du mot choisi en une suite de "_"
for i in range (len(mot)):
    secret_word.append("_")
#reset de la console et commencement
os.system("cls")
print("Bienvenue dans le jeu du pendu !\n")
print("Ici vous jouez contre l'ordinateur, il a choisi un mot et c'est à vous de le trouver !\n")
print(" ".join(secret_word),"\n")
while "_" in secret_word and n < 10: #conditions de victoire
    answer = input(str("Entrez une lettre ou un mot : ")).upper().strip()#mise en majuscules de tous les caractères entrés
    if answer == mot: #si le mot est trouvé d'un coup
        os.system("cls")
        one_shot=1
        for i in range(len(mot)):
            secret_word[i]=mot[i]
    elif answer in mot: #si une lettre est trouvée
        os.system("cls")
        for i in range(len(mot)):
            if mot[i] == answer:
                secret_word[i] = answer
    elif answer in wrongs: #si une lettre erronée est entrée à nouveau
        os.system("cls")
        print("Déjà essayé attention ! \n")
    else: #si une lettre entrée est fausse
        os.system("cls")
        n += 1
        wrongs.append(answer)
    print(" ".join(secret_word),"\n")
    print(hanged[n],"\n")
    print("Lettres et mots incorrects : ",", ".join(wrongs),"\n")

#conditions de victoires
if n<10 and one_shot==0: #si le mot est trouvé
    print("Bravo ! Le mot était :", mot)
elif one_shot==1: #si le mot est trouvé d'un coup
    print("Bravo ! Le mot était :",mot,", vous l'avez trouvé d'un coup !")
else: #si le mot n'a pas été trouvé
    print("Perdu ! Le mot était :", mot)