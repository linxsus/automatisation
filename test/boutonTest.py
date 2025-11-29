# -*- coding: utf-8 -*-
"""
Tests pour le bouton avec simulation
"""
from indexList import listAction
from Logger import logger
from Bouton import Bouton

class BoutonTest(Bouton):
    def cliquerPosition(self, x, y):
        return True

    def trouverImage(self, name, min_scale=0.9, max_scale=1.1, step=0.05, threshold=0.8):
        if name == listAction.getitem():
            logger.info(f"Image trouvée {name}: {listAction.getitem()}")
            listAction.inc()
            return 1, 1
        else:
            logger.info(f"Image recherchée {name} != {listAction.getitem()}")
        return None
