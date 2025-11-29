# -*- coding: utf-8 -*-
"""
Exemple d'utilisation de la boucle principale avec gestion de déconnexion
"""
import sys
import os

# Ajouter le dossier parent au PATH
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from Erreur import Erreur
from Action import Action
from Logger import logger

class ErreurDeconnexion(Erreur):
    """
    Erreur qui détecte une déconnexion et marque le manoir pour passage au suivant
    """
    
    def condition(self):
        """Vérifie si l'image de déconnexion est présente"""
        self.conditionExecuter = True
        return self.manoire.bouton.imagePresente("deja connecter.png")
    
    def run(self):
        """
        Gère la déconnexion en marquant le manoir comme "fin"
        La boucle main passera automatiquement au manoir suivant
        """
        logger.warning(f"🔌 Déconnexion détectée sur {self.manoire.nom_fenetre}")
        
        # Cliquer sur OK si présent
        pos = self.manoire.bouton.trouverImage("ok.png")
        if pos:
            self.manoire.bouton.cliquerPosition(*pos)
            logger.info("Clic sur OK effectué")
        
        # Marquer ce manoir comme "fin" temporairement
        # La boucle main va passer au suivant
        logger.info("Marquage du manoir pour changement")
        self.manoire.fin = True
        
        return True


class ActionAvecGestionDeconnexion(Action):
    """
    Action qui inclut automatiquement la gestion de déconnexion
    """
    
    def __init__(self, manoire):
        super().__init__(manoire, erreursAGerer=[ErreurDeconnexion])


class ActionVoler(ActionAvecGestionDeconnexion):
    """Exemple d'action de vol avec gestion auto de déconnexion"""
    
    def condition(self):
        self.conditionExecuter = True
        return True
    
    def run(self):
        logger.info("Tentative de vol...")
        
        # Rechercher
        pos = self.manoire.bouton.trouverImage("rechercher.png")
        if pos:
            self.manoire.bouton.cliquerPosition(*pos)
        
        # Explorer
        pos = self.manoire.bouton.trouverImage("explorer.png")
        if pos:
            self.manoire.bouton.cliquerPosition(*pos)
        
        # Voler
        pos = self.manoire.bouton.trouverImage("voler2.png")
        if pos:
            self.manoire.bouton.cliquerPosition(*pos)
        
        return True


# ============ EXEMPLE D'UTILISATION ============

def exemple_avec_deconnexion():
    """
    Montre comment configurer les manoirs avec gestion de déconnexion
    """
    from ManoireTest import ManoireTest
    
    # Créer les manoirs
    manoir1 = ManoireTest()
    manoir1.nom_fenetre = "Compte 1"
    manoir1.temps_alloue = 300  # 5 minutes
    
    manoir2 = ManoireTest()
    manoir2.nom_fenetre = "Compte 2"
    manoir2.temps_alloue = 300
    
    # Lier les manoirs
    manoir1.manoireNext = manoir2
    manoir2.manoireNext = manoir1
    
    # Configurer les actions avec gestion auto de déconnexion
    manoir1.sequenceActions.add([
        ActionVoler(manoir1),
        ActionVoler(manoir1),
        ActionVoler(manoir1),
    ])
    
    manoir2.sequenceActions.add([
        ActionVoler(manoir2),
        ActionVoler(manoir2),
    ])
    
    logger.info("Configuration terminée")
    logger.info("Si 'deja connecter.png' apparaît, le manoir sera marqué fin=True")
    logger.info("La boucle main passera automatiquement au manoir suivant")
    
    return manoir1, manoir2


def exemple_reactivation_manoir():
    """
    Exemple : réactiver un manoir après un certain temps
    """
    from Manoire import Manoire
    import time
    
    manoir = Manoire()
    manoir.nom_fenetre = "Test"
    manoir.fin = True  # Désactivé au départ
    
    logger.info(f"Manoir désactivé: fin={manoir.fin}")
    
    # Simuler une attente
    time.sleep(2)
    
    # Réactiver le manoir
    manoir.fin = False
    logger.info(f"Manoir réactivé: fin={manoir.fin}")
    
    return manoir


if __name__ == "__main__":
    logger.info("="*60)
    logger.info("Exemples de gestion multi-manoirs")
    logger.info("="*60)
    
    # Exemple 1 : Configuration avec déconnexion
    logger.info("\n--- Exemple 1: Gestion déconnexion ---")
    m1, m2 = exemple_avec_deconnexion()
    
    # Exemple 2 : Réactivation
    logger.info("\n--- Exemple 2: Réactivation ---")
    exemple_reactivation_manoir()
    
    logger.info("\n" + "="*60)
    logger.info("Pour lancer la boucle complète, utilisez main.py")
    logger.info("="*60)
