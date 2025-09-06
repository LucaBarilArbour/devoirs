#cost poid astronote 
#cont poid du module
#const vip 
# var nb astronote
#var nb de module 
# nb de carburant
# poid total
from random import choice 
POID_ASTRONOTE = 80
POID_MODULE = 500
VIP = 50
nombre_astronotes = int(input("Entré le nombre d'astronotes:"))
nombre_de_modules = int(input("Entré le nombre de modules:"))
nom_de_la_mission = input("Quelle est le nom de la mission?:")

def prendre_le_poid(quantite, poids):
    """
    Détermine le poid des astronotes et des modules
    :parm quantite: prend le nombre personnes ou de modules
    :parm poids: prend le poids associée 
    :return: le poid total de la quantite * poids
    """
    return quantite*poids

def calculer_le_poid_total(poids_astronotes, poids_modules):
    """
    Détermine le poid total de la mission
    :parm poids_astronotes: le poids total des astronotes
    :parm poids_modules: le poid total des modules
    :return: poids_astronotes+poids_modules
    """
    return poids_astronotes+poids_modules

def mission_vip():
    if int(choice([True, False])) == 1:
        return VIP
    return 0

def calculer_le_carburant():
    carburant_avant_vip = poid_total*2
    carburant_apres_vip = carburant_avant_vip + status_vip
    return carburant_avant_vip, carburant_apres_vip

def status_de_la_mission():
    if carburant_apres_vip == carburant_avant_vip:
        return "Mission régulière"
    return f"Mission VIP, le bonus VIP est applicable.\n        Carburant après bonus VIP: {carburant_apres_vip} litres"

def peux_decoller():
    if carburant_apres_vip == carburant_avant_vip:
        return "Départ interdit (tempête solaire)"
    return "Départ autorisé uniquement car mission VIP"

if __name__ == "__main__":
    status_vip = mission_vip()
    poid_des_astronotes = prendre_le_poid(nombre_astronotes, POID_ASTRONOTE)
    poid_des_modules = prendre_le_poid(nombre_de_modules, POID_MODULE)
    poid_total = calculer_le_poid_total(poid_des_astronotes, poid_des_modules)
    carburant_avant_vip, carburant_apres_vip = calculer_le_carburant()


    print(f"""
    ###############################################
    RAPPORT DE MISSION: {nom_de_la_mission.upper()}
    Nom mission: {nom_de_la_mission.center(30, "-")}
    Nombre d'astronotes: {nombre_astronotes} (masse total {poid_des_astronotes} kg)
    Nombre modules: {nombre_de_modules} (masse total {poid_des_modules} kg)
    Masse total de la navette: {calculer_le_poid_total(poid_des_astronotes,poid_des_modules)} kg
    Carburant nécessaire: {carburant_avant_vip} litres
    {status_de_la_mission()}
    Mission réalisable (carburant suffisant)
    {peux_decoller()}
    ###############################################
    """)
