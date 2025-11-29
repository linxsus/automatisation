# -*- coding: utf-8 -*-
"""
Classe de base pour tous les éléments (Actions, Erreurs)
"""
from Logger import logger

class Item:
    def __init__(self, manoire):
        self.manoire = manoire
        self.conditionExecuter = False
        self.executer = False
        
    def condition(self):
        """Vérifie si l'item peut être exécuté"""
        self.conditionExecuter = True
        return True

    def execute(self):
        """Exécute l'item si sa condition est remplie"""
        if not self.conditionExecuter:
            self.condition()
            
        if self.conditionExecuter:
            result = self.run()
        else:
            result = False
            
        self.executer = True
        return result
    
    def run(self):
        """Méthode à implémenter par les sous-classes"""
        raise NotImplementedError(
            f"{self.__class__.__name__} doit implémenter la méthode run()"
        )
        
    def __repr__(self):
        return (f"<nom={self.__class__.__name__} "
                f"conditionExecuter={self.conditionExecuter} "
                f"executer={self.executer}>")
