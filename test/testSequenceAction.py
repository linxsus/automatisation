# -*- coding: utf-8 -*-
"""
Tests pour la séquence d'actions
"""
import sys
import os
from ActionTest import TestActionTrue, TestActionFalse
from ErreurTest import ErreurTestTrue, ErreurTestFalse
from ManoireTest import ManoireTest

# Ajoute le dossier parent au PATH
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from Item import Item
from Logger import logger
from Erreur import Erreur

if __name__ == "__main__":
    manoire = ManoireTest()
    item = Item(manoire)
    logger.info(f"{item}")
    
    erreur = Erreur(manoire)
    logger.info(f"{erreur}")
    
    test = manoire.sequenceActions
    
    # Ajouter des actions avec gestion d'erreurs
    test.add(TestActionTrue(manoire, [ErreurTestTrue, ErreurTestFalse])) 
    test.add(TestActionFalse(manoire, [ErreurTestTrue, ErreurTestFalse]))
    
    logger.info(f"{test}")
    
    for action in test:
        action.execute()
