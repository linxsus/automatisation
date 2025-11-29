# -*- coding: utf-8 -*-
"""
Gestion de listes indexées pour les tests
"""

class IndexedList:
    def __init__(self, listOriginal):
        self.list = listOriginal
        self.index = 0

    def getitem(self):
        if self.index >= len(self.list):
            self.index = 0
        return self.list[self.index]

    def inc(self):
        self.index += 1

    def reset(self):
        self.index = 0

volerlist = [
    'rechercher.png',
    'explorer.png',
    'voler2.png',
    'voler vert2.png',
    
    'rechercher.png',
    'explorer.png',
    'voler2.png',
    'investir.png',
    
    'rechercher.png',
    'explorer.png',
    'voler2.png',
    '5 equipe max.png',
    
    'rechercher.png',
    'explorer.png',
    'voler2.png',
    'volerGris.png',
    
    'rechercher.png',
    'explorer.png',
    'voler2.png',
    'voler vert2.png',
    '5 5.png',
    
    'deja connecter.png'
]
     
attaquerlist = [
    'rechercher.png',
    'explorer.png',
    'aller a.png',
    'attaquer vert.png',
    
    'rechercher.png',
    'explorer.png',
    'aller a.png',
    'energy.png',
    'utiliser.png',
    'utiliser.png',
    'utiliser.png',
    'attaquer vert.png',
    
    'rechercher.png',
    'explorer.png',
    'aller a.png',
    'energy.png',
    'utiliser.png',
    'utiliser.png',
    'ok.png',
    'ok.png',
    'attaquer vert.png',
    '5 5.png',
    
    'rechercher.png',
    'explorer.png',
    'aller a.png',
    'energy.png',
    'obtenir utiliser.png',
    'obtenir utiliser.png',
    '200Or.png',
    'acheter.png',
    'attaquer vert.png',
    
    'deja connecter.png'
]

# Instance globale pour les tests
listAction = IndexedList(attaquerlist)
