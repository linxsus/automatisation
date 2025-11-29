# -*- coding: utf-8 -*-
"""
Classe pour les interactions avec l'interface (clics, détection d'images)
"""
import pyautogui
import numpy as np
import cv2
from pyautogui import ImageNotFoundException
from Logger import logger

class Bouton:
    """Gestion des interactions avec l'interface utilisateur"""
    
    def cliquerPosition(self, x, y):
        """Clique à une position donnée"""
        pyautogui.click(x=x, y=y)
    
    def trouverImage(self, template_path, min_scale=0.9, max_scale=1.1, 
                     step=0.05, threshold=0.8):
        """
        Trouve une image dans l'écran avec multi-échelles
        
        Args:
            template_path: Chemin relatif dans le dossier images/
            min_scale: Échelle minimale de recherche
            max_scale: Échelle maximale de recherche
            step: Pas d'incrémentation
            threshold: Seuil de confiance (0-1)
            
        Returns:
            Tuple (x, y) du centre de l'image ou None si non trouvée
        """
        template_path = f"images/{template_path}"
        
        try:
            screenshot = pyautogui.screenshot()
            screenshot = cv2.cvtColor(np.array(screenshot), cv2.COLOR_RGB2BGR)
            template = cv2.imread(template_path)
            
            if template is None:
                logger.error(f"Template non trouvé: {template_path}")
                return None
            
            for scale in np.arange(min_scale, max_scale, step):
                resized_template = cv2.resize(
                    template, None, fx=scale, fy=scale, 
                    interpolation=cv2.INTER_AREA
                )
                res = cv2.matchTemplate(
                    screenshot, resized_template, cv2.TM_CCOEFF_NORMED
                )
                _, max_val, _, max_loc = cv2.minMaxLoc(res)
                
                if max_val >= threshold:
                    h, w = resized_template.shape[:2]
                    center_x = max_loc[0] + w // 2
                    center_y = max_loc[1] + h // 2
                    logger.debug(
                        f"Image trouvée: {template_path} à ({center_x}, {center_y})"
                    )
                    return center_x, center_y
            
            logger.debug(f"Image non trouvée: {template_path}")
            return None
            
        except Exception as e:
            logger.error(f"Erreur lors de la recherche d'image: {e}")
            return None
    
    def imagePresente(self, name):
        """Vérifie si une image est présente à l'écran"""
        try:
            return self.trouverImage(name) is not None
        except ImageNotFoundException:
            return False
