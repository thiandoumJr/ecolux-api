from .models import (Celebrity)
import random

def select_random_celebrity(usage):
    celebrities = Celebrity.objects.filter(usage=usage, active=True)
    if (celebrities and (len(celebrities) > 0)):
        picked_number = random.randint(0, len(celebrities) - 1)
        return celebrities[picked_number]
    return None

def getListWithoutDuplicatedObject(liste):
    newListe = []
    for obj in liste:
        found = False
        for obj2 in newListe:
            if(obj['id'] == obj2['id']):
                found = True
        if(not(found)):
            newListe.append(obj)
    return newListe


def getListWithoutDuplicates(liste):
    newListe = []
    for item in liste:
        found = False
        for item2 in newListe:
            if(item == item2):
                found = True
        if(not(found)):
            newListe.append(item)
    return newListe

def est_multiple_de_100(nombre):
    return (nombre % 100) == 0

def est_multiple_de_200(nombre):
    return (nombre % 200) == 0
