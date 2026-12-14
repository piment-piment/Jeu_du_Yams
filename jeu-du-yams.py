import random
dico = {'Brelan' : None, 'Carré': None, 'Full': None, 'Petite suite': None, 'Grande suite': None, 'Yams': None, \
        'Chance': None, 'As': None, 'Deux': None, 'Trois': None, 'Quatre': None, 'Cinq': None, 'Six': None, "3": "Troisième et dernier", \
        '2': "Deuxième", "1": "Premier"}

noms = ['As', 'Deux', 'Trois', 'Quatre', 'Cinq', 'Six']
numeros_dé = [1, 2, 3, 4, 5, 6]

def verifier_combinaisons(les_5, dé_1, dé_2, dé_3, dé_4, dé_5):
    if les_5.count(les_5[0]) == 5 and dico['Yams'] == None:
        dico["Yams"] = 50
        print(f"Félicitation tu as fait un Yams à {dico['Yams']} points !!!")
    liste_trier = sorted(les_5)
    if liste_trier in numeros_dé and dico['Grande suite'] == None:
        dico['Grande suite'] = 40
        print("Grande suite à 40 points !")
    if liste_trier in numeros_dé and dico['Petite suite'] == None:
        dico['Petite suite'] = 30
        print("Pas mal, Petite suite à 30 points !")
    if les_5.count(les_5[0]) == 4 and dico['Carré'] == None:
        dico['Carré'] = sum(les_5)
        print(f"Génial tu viens de faire un Carré à {dico['Carré']} points !")
    if les_5.count(les_5[1]) == 4 and dico['Carré'] == None:
        dico['Carré'] = sum(les_5)
        print(f"Trop bien tu as fait un Carré as {dico['Carré']} points !")
    for i in numeros_dé:
        if les_5.count(i) == 3 and les_5.count(i + 1) == 2 or les_5.count(i + 1) == 3 and les_5.count(i) == 2 and dico['Full'] == None:
            dico['Full'] = 25
            print("Génial tu as fait un Full à 25 points !")
    for i in numeros_dé:
        if dico['Brelan'] == None:
            if les_5.count(i) == 3 or les_5.count(i) == 4 or les_5.count(i) == 5:
                dico['Brelan'] = i * les_5.count(i)
                print(f"Waouh, Brelan à {dico["Brelan"]} points tu peux être fière !")
    if sum(les_5) >= 25 and dico["Chance"] == None:
        dico["Chance"] = sum(les_5)
        print(f"Voilà, pour la case chance c'est un bon score de {dico['Chance']} points !")
    meilleur_chiffre = 0
    max_fois = 0
    for i in les_5:
        if dico[noms[i - 1]] == None:
            if les_5.count(i) > max_fois:
                max_fois = les_5.count(i)
                meilleur_chiffre = i
    dico[noms[meilleur_chiffre - 1]] = meilleur_chiffre * max_fois
    print(f"Pas mal tu as quand même fait {meilleur_chiffre * max_fois} points pour {dico[noms[meilleur_chiffre - 1]]} !")

    tour = 1
def joueur(dico, tour):
    for i in range(13):
        dé_1 = random.choice(numeros_dé)
        dé_2 = random.choice(numeros_dé)
        dé_3 = random.choice(numeros_dé)
        dé_4 = random.choice(numeros_dé)
        dé_5 = random.choice(numeros_dé)
        les_5 = [dé_1, dé_2, dé_3, dé_4, dé_5]
        lancer = 1 
        while lancer <= 3:
            if lancer == 1:
                print(f"{dico["1"]} lancer du tour {tour} !")
            elif lancer == 2:
                print(f"{dico["2"]} lancer du tour {tour} !")
            else:
                print(f"{dico["3"]} lancer du tour {tour} !")
            print(les_5)
            lancer += 1
            if lancer > 3:
                verifier_combinaisons(les_5, dé_1, dé_2, dé_3, dé_4, dé_5)
                for i in dico:
                    print(i, dico[i])
                tour += 1
            if tour > 13:
                resultat = 0
                for i in dico:
                    if dico[i] != None:
                        resultat += dico[i]
                    if dico[i] == None:
                        dico[i] = 0
                        resultat += 0
                    print("Terminé !!!")
                    print(f"Tu as fait en tout {resultat} points !\n Merci d'avoir joué.")
                    return
            print("Tu veux changer tes dés (yes/no) ?")
            choix = input()
            while choix.lower() not in ('yes', 'no'):
                print("Attention, tu doit taper ce qui est indiqué.")
                choix = input()
            if choix.lower() == "yes":
                print("Le/lequels souhaites-tu garder ?(donne juste leur position)\n(écrit-les sur une seule ligne puis tape Entrée.")
                dé_garder = input()
                for i in range(5):
                    if str(i + 1) not in dé_garder:
                        les_5[i] = random.choice(numeros_dé)
            else:
                print("Tour terminé !")
                verifier_combinaisons(les_5, dé_1, dé_2, dé_3, dé_4, dé_5)
                tour += 1
                break

joueur(dico, tour=13)
