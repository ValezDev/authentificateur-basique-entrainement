import msvcrt
import sys
import os
import random
import getpass

user = getpass.getuser() 

def authentificator(): # premiere ath avec mot de passe 
    mot_de_passe_correct = "admin"
    nom_utilisateur = input("Nom d'utilisateur : ")
    for tentatives in range(1, 4): 
        mot_de_passe = ""
        touche = ""
        while touche != "\r":
            touche = msvcrt.getch()
            touche = touche.decode()

            if touche == "\r":
                break
            else:
                mot_de_passe += touche
                sys.stdout.write("*")
                sys.stdout.flush()

        if mot_de_passe == mot_de_passe_correct:
            print("Mot de passe correct")
            return True #return True replace break 
        
    print("Acces refuse") # le else du for tentative
    return False

def authentificator2(): # deuxieme auth avk code pin 
    pin = random.randint(1000, 9999)
    bureau = os.path.join(os.path.expanduser("~"), "Desktop") # bureau = C:\User\Desktop
    dossier = os.path.join(bureau, "travail") # dossier = C:\User\Desktop\Travail
    os.makedirs(dossier, exist_ok=True) # crée le dossier travail et continue meme si le dossier est crée 
    fichier_pin = os.path.join(dossier, "PIN.txt") 
    #print("Le fichier pin se trouve ", fichier_pin) #pour savoir ou il est prck des fois il varie de bureau 
    temp = open(fichier_pin, "w")
    temp.write(str(pin))
    temp.close() # par mesure de précaution 

    for tentative in range(1, 4):
        if tentative == 3:
            print("trop de tentatives ")
            bureau2 = os.path.join(os.path.expanduser("~"), "Desktop") #bureau2 = C:\User\Desktop
            travail_dossier = os.path.join(bureau2, "travail") # travail_dossier = C:\User\Desktop\travail 
            os.makedirs(travail_dossier, exist_ok=True)
            brute_force = os.path.join(travail_dossier, "bruteforce_alerte.txt")     
            temp2 = open(brute_force, "w") # crée bruteforce_alerte.txt dans la variable brute_force
            temp2.write(f"brut force detecté chez l'utilisateur {user}\n ")#systeme du brut force 
            temp2.close()
            return False
        else:
            bon_code_pin = input("Quel est le code PIN : ")
            if bon_code_pin == str(pin):
                print("Code pin correct")
                return True
            else:
                print("Code pin incorrect")

if authentificator() and authentificator2():
    print("OK")


