# -*- coding: utf-8 -*-
"""
Initialisation et vérifications pour le manoir
"""
from Logger import logger

class ManoireNonTrouveeException(Exception):
    """Exception levée quand le manoir n'est pas trouvé"""
    pass

def Carte(self):
    """
    Vérifie que nous sommes bien sur la carte du manoir
    
    Raises:
        ManoireNonTrouveeException: Si l'image manoire.png n'est pas trouvée
    """
    # Correction: utiliser trouverImage au lieu de trouver_image
    if self.bouton.trouverImage("manoire.png") is None:
        logger.error("Pas sur la carte du manoir")
        raise ManoireNonTrouveeException(
            "L'image 'manoire.png' n'a pas été trouvée à l'écran"
        )
    
    logger.info("Carte du manoir détectée")
    return True
