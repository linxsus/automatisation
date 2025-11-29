# -*- coding: utf-8 -*-
"""
Gestion de séquences d'actions avec historique
"""
from Logger import logger
from collections import deque
from Action import Action
from copy import deepcopy

class SequenceActions:
    def __init__(self):
        self.actions = []
        self.index = 0
        self.historique = deque(maxlen=20)
        self.fin = False
    
    def add(self, new, position=None):
        """Ajoute une ou plusieurs actions à la séquence"""
        if not isinstance(new, list):
            new = [new]
        
        # Validation de type
        for act in new:
            if not isinstance(act, Action):
                logger.error(
                    f"Impossible d'ajouter {type(act).__name__}: "
                    "doit être une Action"
                )
                continue
            
            if position is None:
                self.actions.append(act)
            else:
                position = max(0, min(position, len(self.actions)))
                self.actions.insert(position, act)
                position += 1  # Décaler pour les éléments suivants
    
    def copy(self):
        """Retourne une copie indépendante"""
        new_copy = SequenceActions()
        new_copy.actions = deepcopy(self.actions)
        return new_copy
    
    # ============ ITÉRATION ============
    
    def __iter__(self):
        self.index = 0
        self.fin = False
        return self
    
    def __next__(self):
        if self.index >= len(self.actions):
            self.fin = True
            raise StopIteration
        
        action = self.actions[self.index]
        self.historique.append(action)
        self.index += 1
        
        # Limiter la taille de la liste d'actions
        if len(self.actions) > 20:
            surplus = len(self.actions) - 20
            self.actions = self.actions[surplus:]
            self.index -= surplus
        
        return action
    
    # ============ ACCÈS ET NAVIGATION ============
    
    def __getitem__(self, idx=-1):
        if idx == -1:
            idx = self.index - 1
        return self.actions[idx]
    
    def __len__(self):
        return len(self.actions)
    
    def rewind(self, n=1):
        """Recule de n actions"""
        self.index = max(0, self.index - n)
        self.fin = False
    
    def end(self):
        """Va à la fin de la séquence"""
        self.index = len(self.actions)
    
    def delete(self, idx=-1):
        """Supprime une action"""
        if idx == -1:
            idx = self.index
        
        if 0 <= idx < len(self.actions):
            del self.actions[idx]
            if self.index > idx:
                self.index -= 1
    
    def reboot(self):
        """Retour au début"""
        self.index = 0
        self.fin = False
    
    def raz(self):
        """Réinitialisation complète"""
        self.__init__()
    
    def isEnd(self):
        """Vérifie si on est à la fin"""
        return self.index >= len(self.actions)
    
    def nextIsPossible(self):
        """Vérifie si la prochaine action peut être exécutée"""
        if self.index < len(self.actions):
            action = self.actions[self.index]
            # Vérifier si l'action a une méthode isPossible
            if hasattr(action, 'isPossible'):
                return action.isPossible()
            # Sinon, vérifier la condition
            return action.condition()
        return False
    
    def get_historique(self):
        """Retourne l'historique"""
        return list(self.historique)
    
    def __str__(self):
        lignes = ["", f"Index: {self.index}/{len(self.actions)}"]
        for i, item in enumerate(self.actions):
            prefix = "-> " if i == self.index else "   "
            lignes.append(f"{prefix}{item}")
        return "\n".join(lignes)
