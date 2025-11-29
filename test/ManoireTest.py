# -*- coding: utf-8 -*-
"""
Classe de test pour Manoire
"""
from Manoire import Manoire 
from boutonTest import BoutonTest

class ManoireTest(Manoire):
    def __init__(self):
        super().__init__()
        self.bouton = BoutonTest()
