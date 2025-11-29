# -*- coding: utf-8 -*-
"""
Tests et exemples d'utilisation pour ActionIf, ActionIfElse et ActionSwitch
"""
import sys
import os

# Ajouter le dossier parent au PATH
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from ActionIf import ActionIf, ActionIfElse, ActionSwitch
from ActionTest import TestActionTrue, TestActionFalse
from ManoireTest import ManoireTest
from Logger import logger

# ============ EXEMPLE 1: ActionIf basique avec fonction ============

def exemple_1_action_if_fonction():
    """Exemple avec une fonction de condition"""
    logger.info("\n" + "="*50)
    logger.info("EXEMPLE 1: ActionIf avec fonction de condition")
    logger.info("="*50)
    
    manoire = ManoireTest()
    
    # Définir une condition
    def detecter_erreur(manoire):
        # Simuler la détection d'une erreur
        # Dans la vraie vie, ce serait: manoire.bouton.imagePresente("erreur.png")
        return True  # Simuler qu'une erreur est présente
    
    # Créer l'ActionIf
    action_if = ActionIf(
        manoire,
        condition_func=detecter_erreur,
        actions_si_vrai=[
            TestActionTrue(manoire),
            TestActionTrue(manoire)
        ],
        actions_si_faux=[
            TestActionFalse(manoire)
        ]
    )
    
    # Ajouter à la séquence
    manoire.sequenceActions.add(action_if)
    
    logger.info(f"\nSéquence avant exécution:\n{manoire.sequenceActions}")
    
    # Exécuter
    for action in manoire.sequenceActions:
        action.execute()
    
    logger.info(f"\nSéquence après exécution:\n{manoire.sequenceActions}")


# ============ EXEMPLE 2: ActionIf avec sous-classe ============

class ActionIfImagePresente(ActionIf):
    """Action If qui vérifie si une image est présente"""
    
    def __init__(self, manoire, image_a_detecter, 
                 actions_si_presente=None, actions_si_absente=None):
        self.image_a_detecter = image_a_detecter
        super().__init__(
            manoire,
            actions_si_vrai=actions_si_presente,
            actions_si_faux=actions_si_absente
        )
    
    def condition(self):
        """Vérifie si l'image est présente"""
        self.conditionExecuter = True
        present = self.manoire.bouton.imagePresente(self.image_a_detecter)
        logger.info(f"Image '{self.image_a_detecter}' présente: {present}")
        return present


def exemple_2_action_if_custom():
    """Exemple avec sous-classe personnalisée"""
    logger.info("\n" + "="*50)
    logger.info("EXEMPLE 2: ActionIf avec condition() surchargée")
    logger.info("="*50)
    
    manoire = ManoireTest()
    
    # Créer l'action avec sous-classe
    action_if = ActionIfImagePresente(
        manoire,
        image_a_detecter="rechercher.png",
        actions_si_presente=[
            TestActionTrue(manoire)
        ],
        actions_si_absente=[
            TestActionFalse(manoire),
            TestActionTrue(manoire)
        ]
    )
    
    manoire.sequenceActions.add(action_if)
    
    logger.info(f"\nSéquence avant:\n{manoire.sequenceActions}")
    
    for action in manoire.sequenceActions:
        action.execute()
    
    logger.info(f"\nSéquence après:\n{manoire.sequenceActions}")


# ============ EXEMPLE 3: ActionIfElse (alias simplifié) ============

def exemple_3_action_if_else():
    """Exemple avec ActionIfElse (syntaxe plus claire)"""
    logger.info("\n" + "="*50)
    logger.info("EXEMPLE 3: ActionIfElse (syntaxe simplifiée)")
    logger.info("="*50)
    
    manoire = ManoireTest()
    
    def est_menu_ouvert(manoire):
        # Dans la vraie vie: manoire.bouton.imagePresente("menu.png")
        return False
    
    action = ActionIfElse(
        manoire,
        condition_func=est_menu_ouvert,
        actions_if=[
            TestActionTrue(manoire)
        ],
        actions_else=[
            TestActionFalse(manoire),
            TestActionTrue(manoire)
        ]
    )
    
    manoire.sequenceActions.add(action)
    
    logger.info(f"\nSéquence avant:\n{manoire.sequenceActions}")
    
    for action in manoire.sequenceActions:
        action.execute()
    
    logger.info(f"\nSéquence après:\n{manoire.sequenceActions}")


# ============ EXEMPLE 4: ActionSwitch ============

def exemple_4_action_switch():
    """Exemple avec ActionSwitch (switch/case)"""
    logger.info("\n" + "="*50)
    logger.info("EXEMPLE 4: ActionSwitch (switch/case)")
    logger.info("="*50)
    
    manoire = ManoireTest()
    
    # Fonction qui détermine l'état du jeu
    def detecter_etat_jeu(manoire):
        # Simuler la détection de l'état
        # Dans la vraie vie, on vérifierait plusieurs images
        if manoire.bouton.imagePresente("rechercher.png"):
            return "menu_principal"
        elif manoire.bouton.imagePresente("explorer.png"):
            return "en_jeu"
        else:
            return "inconnu"
    
    # Créer le switch
    action_switch = ActionSwitch(
        manoire,
        selector_func=detecter_etat_jeu,
        cases={
            "menu_principal": [
                TestActionTrue(manoire),
            ],
            "en_jeu": [
                TestActionFalse(manoire),
                TestActionTrue(manoire)
            ],
            "default": [
                TestActionFalse(manoire)
            ]
        }
    )
    
    manoire.sequenceActions.add(action_switch)
    
    logger.info(f"\nSéquence avant:\n{manoire.sequenceActions}")
    
    for action in manoire.sequenceActions:
        action.execute()
    
    logger.info(f"\nSéquence après:\n{manoire.sequenceActions}")


# ============ EXEMPLE 5: Imbrication d'ActionIf ============

def exemple_5_imbrication():
    """Exemple avec des ActionIf imbriquées"""
    logger.info("\n" + "="*50)
    logger.info("EXEMPLE 5: ActionIf imbriquées")
    logger.info("="*50)
    
    manoire = ManoireTest()
    
    # Première condition
    def niveau_batterie(manoire):
        return True  # Simuler batterie OK
    
    # Deuxième condition (sera dans les actions_si_vrai de la première)
    def connexion_internet(manoire):
        return False  # Simuler pas de connexion
    
    # ActionIf imbriquée
    action_if_internet = ActionIf(
        manoire,
        condition_func=connexion_internet,
        actions_si_vrai=[
            TestActionTrue(manoire)
        ],
        actions_si_faux=[
            TestActionFalse(manoire)
        ]
    )
    
    # ActionIf principale
    action_if_batterie = ActionIf(
        manoire,
        condition_func=niveau_batterie,
        actions_si_vrai=[
            action_if_internet  # ActionIf imbriquée !
        ],
        actions_si_faux=[
            TestActionFalse(manoire)
        ]
    )
    
    manoire.sequenceActions.add(action_if_batterie)
    
    logger.info(f"\nSéquence initiale:\n{manoire.sequenceActions}")
    
    # Exécuter plusieurs fois pour voir l'imbrication
    compteur = 0
    for action in manoire.sequenceActions:
        compteur += 1
        logger.info(f"\n--- Exécution action #{compteur} ---")
        action.execute()
        if compteur > 5:  # Limite de sécurité
            break
    
    logger.info(f"\nSéquence finale:\n{manoire.sequenceActions}")


# ============ EXEMPLE 6: Cas d'usage réel ============

class ActionGererErreurEnergie(ActionIf):
    """Gère l'erreur 'pas assez d'énergie' dans le jeu"""
    
    def __init__(self, manoire):
        from Action import Action  # Import local pour éviter circular import
        
        # Actions à faire si on manque d'énergie
        class ActionUtiliserPotion(Action):
            def run(self):
                logger.info("Utilisation d'une potion d'énergie")
                # self.manoire.bouton.cliquerPosition(x, y)
                return True
        
        class ActionAttendre(Action):
            def run(self):
                logger.info("Attente de la régénération d'énergie")
                # time.sleep(60)
                return True
        
        super().__init__(
            manoire,
            actions_si_vrai=[
                ActionUtiliserPotion(manoire),
            ],
            actions_si_faux=[]  # Rien à faire si pas d'erreur
        )
    
    def condition(self):
        """Vérifie si le message 'pas assez d'énergie' est affiché"""
        self.conditionExecuter = True
        return self.manoire.bouton.imagePresente("energy.png")


def exemple_6_cas_reel():
    """Exemple d'un cas d'usage réel du jeu"""
    logger.info("\n" + "="*50)
    logger.info("EXEMPLE 6: Cas d'usage réel - Gestion énergie")
    logger.info("="*50)
    
    manoire = ManoireTest()
    
    action = ActionGererErreurEnergie(manoire)
    manoire.sequenceActions.add(action)
    
    logger.info(f"\nSéquence avant:\n{manoire.sequenceActions}")
    
    for action in manoire.sequenceActions:
        action.execute()
    
    logger.info(f"\nSéquence après:\n{manoire.sequenceActions}")


# ============ MAIN ============

if __name__ == "__main__":
    # Lancer tous les exemples
    exemple_1_action_if_fonction()
    exemple_2_action_if_custom()
    exemple_3_action_if_else()
    exemple_4_action_switch()
    exemple_5_imbrication()
    exemple_6_cas_reel()
    
    logger.info("\n" + "="*50)
    logger.info("TOUS LES EXEMPLES TERMINÉS")
    logger.info("="*50)
