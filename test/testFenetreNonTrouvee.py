# -*- coding: utf-8 -*-
"""
Test de la gestion "fenêtre non trouvée" → fin=True
"""
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from Manoire import Manoire
from Logger import logger

def test_fenetre_non_trouvee():
    """
    Test : Si la fenêtre n'est pas trouvée, le manoir doit être marqué fin=True
    """
    logger.info("="*60)
    logger.info("TEST : Fenêtre non trouvée → fin=True")
    logger.info("="*60)
    
    # Créer un manoir avec un nom de fenêtre qui n'existe pas
    manoir = Manoire()
    manoir.nom_fenetre = "FenetreBidonQuiNExistePas12345"
    manoir.fin = False  # Au départ, actif
    
    logger.info(f"\nAvant activeFenetre():")
    logger.info(f"  nom_fenetre: {manoir.nom_fenetre}")
    logger.info(f"  fin: {manoir.fin}")
    
    # Essayer d'activer la fenêtre
    logger.info(f"\nAppel de activeFenetre()...")
    manoir.activeFenetre()
    
    logger.info(f"\nAprès activeFenetre():")
    logger.info(f"  fin: {manoir.fin}")
    
    # Vérifier le résultat
    if manoir.fin:
        logger.info("\n✅ TEST RÉUSSI : Le manoir a bien été marqué fin=True")
    else:
        logger.error("\n❌ TEST ÉCHOUÉ : Le manoir n'a pas été marqué fin=True")
    
    logger.info("="*60)
    return manoir.fin


def test_fenetre_existante():
    """
    Test : Si la fenêtre existe, le manoir reste actif
    """
    logger.info("\n" + "="*60)
    logger.info("TEST : Fenêtre existante → fin reste False")
    logger.info("="*60)
    
    # Créer un manoir en mode test
    manoir = Manoire()
    manoir.nom_fenetre = "test"  # Mode test, toujours OK
    manoir.fin = False
    
    logger.info(f"\nAvant activeFenetre():")
    logger.info(f"  nom_fenetre: {manoir.nom_fenetre}")
    logger.info(f"  fin: {manoir.fin}")
    
    # Activer la fenêtre
    logger.info(f"\nAppel de activeFenetre()...")
    manoir.activeFenetre()
    
    logger.info(f"\nAprès activeFenetre():")
    logger.info(f"  fin: {manoir.fin}")
    
    # Vérifier le résultat
    if not manoir.fin:
        logger.info("\n✅ TEST RÉUSSI : Le manoir est resté actif (fin=False)")
    else:
        logger.error("\n❌ TEST ÉCHOUÉ : Le manoir a été marqué fin=True")
    
    logger.info("="*60)
    return not manoir.fin


def test_integration_boucle():
    """
    Test d'intégration : Simulation de la boucle main avec fenêtre non trouvée
    """
    logger.info("\n" + "="*60)
    logger.info("TEST INTÉGRATION : Boucle main avec fenêtre non trouvée")
    logger.info("="*60)
    
    # Créer 3 manoirs
    manoir1 = Manoire()
    manoir1.nom_fenetre = "test"  # OK
    manoir1.temps_alloue = 10
    
    manoir2 = Manoire()
    manoir2.nom_fenetre = "FenetreInexistante"  # Pas OK
    manoir2.temps_alloue = 10
    
    manoir3 = Manoire()
    manoir3.nom_fenetre = "test"  # OK
    manoir3.temps_alloue = 10
    
    # Boucle circulaire
    manoir1.manoireNext = manoir2
    manoir2.manoireNext = manoir3
    manoir3.manoireNext = manoir1
    
    logger.info("\nConfiguration:")
    logger.info(f"  Manoir 1: {manoir1.nom_fenetre} - fin={manoir1.fin}")
    logger.info(f"  Manoir 2: {manoir2.nom_fenetre} - fin={manoir2.fin}")
    logger.info(f"  Manoir 3: {manoir3.nom_fenetre} - fin={manoir3.fin}")
    
    # Simuler la boucle main
    manoire_actuel = manoir1
    nb_iterations = 0
    max_iterations = 5  # Limiter pour le test
    
    logger.info("\nSimulation de la boucle:")
    
    while nb_iterations < max_iterations:
        nb_iterations += 1
        logger.info(f"\n--- Itération {nb_iterations} ---")
        
        # Vérifier si sauté
        if manoire_actuel.fin:
            logger.info(f"⏭️  Manoir '{manoire_actuel.nom_fenetre}' sauté (fin=True)")
            manoire_actuel = manoire_actuel.manoireNext
            continue
        
        # Activer la fenêtre
        logger.info(f"🎮 Activation de '{manoire_actuel.nom_fenetre}'")
        manoire_actuel.activeFenetre()
        
        # Vérifier si fenêtre non trouvée → fin=True
        if manoire_actuel.fin:
            logger.info(f"⚠️  Fenêtre non trouvée, passage au suivant")
        else:
            logger.info(f"✅ Fenêtre OK, exécution normale")
        
        # Passer au suivant
        manoire_actuel = manoire_actuel.manoireNext
    
    logger.info("\n" + "="*60)
    logger.info("État final:")
    logger.info(f"  Manoir 1: fin={manoir1.fin}")
    logger.info(f"  Manoir 2: fin={manoir2.fin} (devrait être True)")
    logger.info(f"  Manoir 3: fin={manoir3.fin}")
    
    # Vérifier
    if manoir2.fin and not manoir1.fin and not manoir3.fin:
        logger.info("\n✅ TEST INTÉGRATION RÉUSSI")
        return True
    else:
        logger.error("\n❌ TEST INTÉGRATION ÉCHOUÉ")
        return False


if __name__ == "__main__":
    # Lancer tous les tests
    logger.info("\n" + "#"*60)
    logger.info("# SUITE DE TESTS : Gestion fenêtre non trouvée")
    logger.info("#"*60 + "\n")
    
    test1 = test_fenetre_non_trouvee()
    test2 = test_fenetre_existante()
    test3 = test_integration_boucle()
    
    # Résumé
    logger.info("\n" + "#"*60)
    logger.info("# RÉSUMÉ DES TESTS")
    logger.info("#"*60)
    logger.info(f"Test 1 (fenêtre non trouvée): {'✅ PASS' if test1 else '❌ FAIL'}")
    logger.info(f"Test 2 (fenêtre existante):   {'✅ PASS' if test2 else '❌ FAIL'}")
    logger.info(f"Test 3 (intégration boucle):  {'✅ PASS' if test3 else '❌ FAIL'}")
    
    if test1 and test2 and test3:
        logger.info("\n🎉 TOUS LES TESTS RÉUSSIS ! 🎉")
    else:
        logger.error("\n⚠️  CERTAINS TESTS ONT ÉCHOUÉ")
    
    logger.info("#"*60 + "\n")
