# -*- coding: utf-8 -*-
"""
Action conditionnelle qui ajoute des actions à la séquence selon une condition
"""
from Action import Action
from Logger import logger

class ActionIf(Action):
    """
    Action qui exécute différentes séquences d'actions selon une condition
    
    Exemple d'utilisation:
        def ma_condition(manoire):
            return manoire.bouton.imagePresente("error.png")
        
        action_if = ActionIf(
            manoire,
            condition_func=ma_condition,
            actions_si_vrai=[Action1(manoire), Action2(manoire)],
            actions_si_faux=[Action3(manoire)]
        )
    """
    
    def __init__(self, manoire, condition_func=None, 
                 actions_si_vrai=None, actions_si_faux=None,
                 position_insertion=None, erreursAGerer=None):
        """
        Initialise l'action conditionnelle
        
        Args:
            manoire: Instance de Manoire
            condition_func: Fonction qui prend manoire en paramètre et retourne bool
                          Si None, surcharger condition() dans une sous-classe
            actions_si_vrai: Liste d'actions à ajouter si condition est True
            actions_si_faux: Liste d'actions à ajouter si condition est False
            position_insertion: Position où insérer les actions (None = après l'action courante)
            erreursAGerer: Gestionnaires d'erreurs pour cette action
        """
        # Important : stocker condition_func AVANT d'appeler super().__init__
        self.condition_func = condition_func
        
        super().__init__(manoire, erreursAGerer)
        
        self.actions_si_vrai = actions_si_vrai if actions_si_vrai is not None else []
        self.actions_si_faux = actions_si_faux if actions_si_faux is not None else []
        self.position_insertion = position_insertion
        self.resultat_condition = None
        
    def condition(self):
        """
        Évalue la condition pour choisir la branche.
        
        Si condition_func est fournie, l'utilise.
        Sinon, surcharger cette méthode dans une sous-classe.
        
        Cette méthode fait double usage :
        1. Dire que l'action est exécutable (toujours True pour le parent)
        2. Retourner la vraie condition métier
        
        Returns:
            bool: True ou False selon votre logique
        """
        if self.condition_func is not None:
            try:
                self.conditionExecuter = True
                return self.condition_func(self.manoire)
            except Exception as e:
                logger.error(f"Erreur lors de l'évaluation de la condition: {e}")
                self.conditionExecuter = True
                return False
        else:
            # Par défaut, toujours True
            # Surcharger cette méthode pour votre logique
            self.conditionExecuter = True
            return True
    
    def run(self):
        """
        Exécute l'action conditionnelle:
        1. Évalue la condition
        2. Ajoute les actions appropriées à la séquence
        """
        # Évaluer la condition (appelle condition() qui retourne True/False)
        self.resultat_condition = self.condition()
        
        # Choisir les actions à ajouter
        if self.resultat_condition:
            actions_a_ajouter = self.actions_si_vrai
            branche = "VRAI"
        else:
            actions_a_ajouter = self.actions_si_faux
            branche = "FAUX"
        
        # Logger l'information
        nb_actions = len(actions_a_ajouter)
        logger.info(
            f"ActionIf: Condition = {branche}, "
            f"ajout de {nb_actions} action(s)"
        )
        
        # Ajouter les actions à la séquence
        if actions_a_ajouter:
            # Déterminer la position d'insertion
            if self.position_insertion is not None:
                position = self.position_insertion
            else:
                # Par défaut: juste après l'action courante
                position = self.manoire.sequenceActions.index
            
            # Ajouter les actions
            self.manoire.sequenceActions.add(actions_a_ajouter, position=position)
            
            logger.debug(
                f"Actions ajoutées à la position {position}: "
                f"{[a.__class__.__name__ for a in actions_a_ajouter]}"
            )
        else:
            logger.debug("Aucune action à ajouter pour cette branche")
        
        return True
    
    def __repr__(self):
        nb_vrai = len(self.actions_si_vrai)
        nb_faux = len(self.actions_si_faux)
        condition_str = (
            self.condition_func.__name__ if self.condition_func 
            else "condition_custom"
        )
        
        return (
            f"ActionIf <condition={condition_str}, "
            f"si_vrai={nb_vrai} actions, "
            f"si_faux={nb_faux} actions, "
            f"résultat={self.resultat_condition}>"
        )


class ActionIfElse(ActionIf):
    """
    Version simplifiée avec juste if/else
    Alias pour ActionIf mais avec des noms de paramètres plus clairs
    """
    
    def __init__(self, manoire, condition_func=None,
                 actions_if=None, actions_else=None,
                 position_insertion=None, erreursAGerer=None):
        super().__init__(
            manoire=manoire,
            condition_func=condition_func,
            actions_si_vrai=actions_if,
            actions_si_faux=actions_else,
            position_insertion=position_insertion,
            erreursAGerer=erreursAGerer
        )


class ActionSwitch(Action):
    """
    Action switch/case qui choisit parmi plusieurs séquences selon une valeur
    
    Exemple:
        def get_etat(manoire):
            if manoire.bouton.imagePresente("menu.png"):
                return "menu"
            elif manoire.bouton.imagePresente("jeu.png"):
                return "jeu"
            return "inconnu"
        
        action_switch = ActionSwitch(
            manoire,
            selector_func=get_etat,
            cases={
                "menu": [Action1(manoire), Action2(manoire)],
                "jeu": [Action3(manoire)],
                "default": [ActionRetour(manoire)]
            }
        )
    """
    
    def __init__(self, manoire, selector_func=None, cases=None,
                 position_insertion=None, erreursAGerer=None):
        """
        Args:
            manoire: Instance de Manoire
            selector_func: Fonction qui retourne une clé (string)
                          Si None, surcharger condition() pour retourner la clé
            cases: Dict {clé: [liste d'actions]}
                   La clé "default" est utilisée si aucune correspondance
            position_insertion: Position d'insertion des actions
            erreursAGerer: Gestionnaires d'erreurs
        """
        # Stocker selector_func AVANT super().__init__
        self.selector_func = selector_func
        
        super().__init__(manoire, erreursAGerer)
        
        self.cases = cases if cases is not None else {}
        self.position_insertion = position_insertion
        self.valeur_selectionnee = None
        
    def condition(self):
        """
        Pour ActionSwitch, retourne la clé du case à exécuter.
        
        Si selector_func est fournie, l'utilise.
        Sinon, surcharger cette méthode pour retourner une string (clé).
        
        Returns:
            str: Clé du case à exécuter
        """
        if self.selector_func is not None:
            try:
                self.conditionExecuter = True
                return self.selector_func(self.manoire)
            except Exception as e:
                logger.error(f"Erreur dans selector_func: {e}")
                self.conditionExecuter = True
                return "default"
        else:
            # Par défaut retourne "default"
            # Surcharger pour votre logique
            self.conditionExecuter = True
            return "default"
    
    def run(self):
        """Exécute le switch"""
        # Obtenir la valeur via condition()
        self.valeur_selectionnee = self.condition()
        
        logger.info(f"ActionSwitch: valeur sélectionnée = {self.valeur_selectionnee}")
        
        # Trouver les actions correspondantes
        actions_a_ajouter = self.cases.get(
            self.valeur_selectionnee,
            self.cases.get("default", [])
        )
        
        # Ajouter les actions
        if actions_a_ajouter:
            position = (
                self.position_insertion 
                if self.position_insertion is not None 
                else self.manoire.sequenceActions.index
            )
            
            self.manoire.sequenceActions.add(actions_a_ajouter, position=position)
            
            logger.info(
                f"Ajout de {len(actions_a_ajouter)} action(s) "
                f"pour case '{self.valeur_selectionnee}'"
            )
        else:
            logger.warning(
                f"Aucune action trouvée pour case '{self.valeur_selectionnee}'"
            )
        
        return True
    
    def __repr__(self):
        nb_cases = len(self.cases)
        return (
            f"ActionSwitch <cases={nb_cases}, "
            f"valeur={self.valeur_selectionnee}>"
        )
