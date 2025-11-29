# -*- coding: utf-8 -*-
"""
Actions avec gestion d'erreurs associées
"""
import pyautogui
import time
from Logger import logger
from Item import Item

class Action(Item):
    def __init__(self, manoire, erreursAGerer=None):
        super().__init__(manoire)
        
        # Éviter le piège des listes mutables
        if erreursAGerer is None:
            erreursAGerer = []
        
        # Normaliser les erreurs (classes -> instances)
        self.erreurs = []
        for e in erreursAGerer:
            if isinstance(e, type):
                try:
                    instance = e(manoire)
                except TypeError:
                    logger.warning(
                        f"Impossible d'instancier {e.__name__} sans arguments"
                    )
                    continue
                self.erreurs.append(instance)
            else:
                self.erreurs.append(e)
    
    def execute(self):
        """Exécute l'action et gère les erreurs si elle échoue"""
        result = super().execute()
        
        # CORRECTION: gérer les erreurs quand ça ÉCHOUE
        if not result:
            self.logErreur()
            self.execErreur()
        
        return result
    
    def execErreur(self):
        """Exécute les gestionnaires d'erreur jusqu'à ce qu'un réussisse"""
        for err in self.erreurs:
            if err.execute():
                logger.info(f"Erreur corrigée par {err.__class__.__name__}")
                break
    
    def logErreur(self):
        """Enregistre l'erreur avec screenshot"""
        nom_base = "capture"
        horodatage = time.strftime("%Y-%m-%d_%H-%M-%S")
        nom_fichier = f"captures/{nom_base}_{horodatage}.png"
        
        lignes = [
            "",
            f"Erreur dans l'action: {self.__class__.__name__}",
            f"Manoire: {self.manoire}",
            f"Séquence: {self.manoire.sequenceActions}",
            ""
        ]
        logger.error("\n".join(lignes))
        
        time.sleep(1)
        try:
            screenshot = pyautogui.screenshot()
            screenshot.save(nom_fichier)
            logger.info(f"Capture enregistrée: {nom_fichier}")
        except Exception as e:
            logger.error(f"Erreur lors de la capture: {e}")
    
    def __repr__(self):
        noms = [
            err.__class__.__name__ if hasattr(err, '__class__') 
            else err.__name__ 
            for err in self.erreurs
        ]
        str_erreurs = ", ".join(noms) if noms else "aucune"
        parent = super().__repr__()
        return f"Action {parent} <erreurs=[{str_erreurs}]>"
