# -*- coding: utf-8 -*-
"""
Gestionnaires d'erreurs pour les actions
"""
from Item import Item

class Erreur(Item):
    """Classe de base pour les gestionnaires d'erreurs"""
    
    def __repr__(self):
        return f"Erreur {super().__repr__()}"
