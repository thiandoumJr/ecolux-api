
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
