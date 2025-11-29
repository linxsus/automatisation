# -*- coding: utf-8 -*-
"""
Gestion des fenêtres d'application
"""
import pygetwindow as gw
import time
from Logger import logger

def init_fenetre(nom_fenetre, manoire=None):
    """
    Initialise et active une fenêtre
    
    Args:
        nom_fenetre: Titre de la fenêtre à chercher
        manoire: Instance de Manoire (optionnel). Si fourni et fenêtre non trouvée,
                 met manoire.fin = True
        
    Returns:
        Tuple (largeur, hauteur) ou (0, 0) si échec
    """
    if nom_fenetre == "test":
        logger.info(f"[TEST] init_fenetre simulée pour '{nom_fenetre}'")
        return True
    
    windows = gw.getWindowsWithTitle(nom_fenetre)
    
    if not windows:
        logger.error(f"Fenêtre non trouvée: {nom_fenetre}")
        
        # Marquer le manoir pour passage au suivant
        if manoire is not None:
            logger.warning(
                f"Marquage du manoir '{nom_fenetre}' pour passage au suivant (fin=True)"
            )
            manoire.fin = True
        
        return 0, 0
    
    win = windows[0]
    time.sleep(1)
    logger.info(
        f"Fenêtre trouvée: position=({win.left},{win.top}) "
        f"taille=({win.width}x{win.height})"
    )
    
    # Activer la fenêtre si nécessaire
    if not win.isActive:
        try:
            win.minimize()
            time.sleep(1)
            win.restore()
            time.sleep(1)
            win.activate()
            time.sleep(1)
            logger.info("Fenêtre activée")
        except Exception as e:
            logger.error(f"Erreur lors de l'activation: {e}")
            
            # Marquer le manoir pour passage au suivant
            if manoire is not None:
                logger.warning(
                    f"Erreur d'activation, marquage du manoir '{nom_fenetre}' "
                    "pour passage au suivant (fin=True)"
                )
                manoire.fin = True
            
            return 0, 0
    
    return win.width, win.height
