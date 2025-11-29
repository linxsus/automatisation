# -*- coding: utf-8 -*-
"""
Boucle principale pour gérer plusieurs manoirs en rotation
"""
import time
from Logger import logger
from Manoire import Manoire

def main():
    """
    Boucle principale qui gère la rotation entre plusieurs manoirs
    
    Gestion via une liste de manoirs :
    - Liste dynamique : manoirs = [manoir1, manoir2, manoir3]
    - Index circulaire : parcourt la liste en boucle
    
    Chaque manoir :
    - A un temps alloué (temps_alloue en secondes)
    - Peut être désactivé (fin=True pour être sauté)
    - Peut forcer passage au suivant (manoireNext=True)
    
    La boucle :
    1. Saute les manoirs avec fin=True
    2. Saute les manoirs avec manoireNext=False (reste sur le même)
    3. Active la fenêtre du manoir
    4. Exécute les actions pendant temps_alloue secondes
    5. Si manoireNext=True, passe au manoir suivant
    """
    
    # ============ CONFIGURATION DES MANOIRS ============
    
    logger.info("="*60)
    logger.info("Initialisation des manoirs")
    logger.info("="*60)
    
    # Créer les manoirs
    manoir1 = Manoire()
    manoir1.nom_fenetre = "Compte 1"
    manoir1.temps_alloue = 600  # 10 minutes
    manoir1.fin = False  # Actif
    manoir1.manoireNext = True  # Passe au suivant après exécution
    
    manoir2 = Manoire()
    manoir2.nom_fenetre = "Compte 2"
    manoir2.temps_alloue = 300  # 5 minutes
    manoir2.fin = False  # Actif
    manoir2.manoireNext = True  # Passe au suivant après exécution
    
    manoir3 = Manoire()
    manoir3.nom_fenetre = "Compte 3"
    manoir3.temps_alloue = 450  # 7.5 minutes
    manoir3.fin = True  # Désactivé pour l'exemple
    manoir3.manoireNext = True  # Passe au suivant après exécution
    
    # ✨ Liste dynamique de manoirs
    manoirs = [manoir1, manoir2, manoir3]
    
    logger.info(f"\nNombre de manoirs: {len(manoirs)}")
    for i, m in enumerate(manoirs):
        logger.info(
            f"  [{i}] {m.nom_fenetre} - {m.temps_alloue}s - "
            f"Actif: {not m.fin} - Next: {m.manoireNext}"
        )
    
    # TODO: Configurer les séquences d'actions pour chaque manoir
    # Exemple :
    # from ActionTest import TestActionTrue
    # manoir1.sequenceActions.add(TestActionTrue(manoir1))
    
    # ============ BOUCLE PRINCIPALE ============
    
    index_actuel = 0
    nb_cycles = 0
    
    logger.info("\n" + "="*60)
    logger.info("Démarrage de la boucle principale")
    logger.info(f"Mode: Liste dynamique ({len(manoirs)} manoirs)")
    logger.info("="*60 + "\n")
    
    try:
        while True:
            nb_cycles += 1
            
            # Récupérer le manoir actuel
            manoire_actuel = manoirs[index_actuel]
            
            # -------- Vérifier si le manoir est actif --------
            if manoire_actuel.fin:
                logger.info(
                    f"⏭️  Manoir [{index_actuel}] '{manoire_actuel.nom_fenetre}' "
                    "ignoré (fin=True)"
                )
                # Passer au suivant (circulaire)
                index_actuel = (index_actuel + 1) % len(manoirs)
                continue
            
            # -------- Vérifier si on doit rester sur ce manoir --------
            if not manoire_actuel.manoireNext:
                logger.debug(
                    f"🔒 Manoir [{index_actuel}] '{manoire_actuel.nom_fenetre}' "
                    "conservé (manoireNext=False)"
                )
                # On reste sur ce manoir, pas d'incrémentation
            
            # -------- Démarrer ce manoir --------
            logger.info("\n" + "-"*60)
            logger.info(
                f"🎮 Cycle #{nb_cycles} - Manoir [{index_actuel}] : "
                f"{manoire_actuel.nom_fenetre}"
            )
            logger.info(
                f"⏱️  Temps alloué: {manoire_actuel.temps_alloue}s "
                f"({manoire_actuel.temps_alloue/60:.1f} min)"
            )
            logger.info("-"*60)
            
            # Activer la fenêtre du manoir
            try:
                manoire_actuel.activeFenetre()
            except Exception as e:
                logger.error(f"Erreur lors de l'activation de la fenêtre: {e}")
                
                # Si erreur d'activation, passer au suivant
                if manoire_actuel.fin:
                    logger.info("Fenêtre non trouvée, passage au manoir suivant")
                    index_actuel = (index_actuel + 1) % len(manoirs)
                    continue
            
            # Vérifier si fenêtre non trouvée → fin=True
            if manoire_actuel.fin:
                logger.warning(
                    f"⚠️  Fenêtre non trouvée pour '{manoire_actuel.nom_fenetre}', "
                    "passage au suivant"
                )
                index_actuel = (index_actuel + 1) % len(manoirs)
                continue
            
            # Démarrer le chronomètre
            manoire_actuel.heure_debut = time.time()
            nb_actions = 0
            
            # -------- Boucle d'exécution du manoir --------
            while True:
                # Calculer le temps écoulé
                temps_ecoule = time.time() - manoire_actuel.heure_debut
                temps_restant = manoire_actuel.temps_alloue - temps_ecoule
                
                # Vérifier si le temps est écoulé
                if temps_ecoule >= manoire_actuel.temps_alloue:
                    logger.info(
                        f"⏰ Temps écoulé pour {manoire_actuel.nom_fenetre} "
                        f"({nb_actions} actions exécutées)"
                    )
                    break
                
                # Afficher le temps restant (tous les 20 actions)
                if nb_actions % 20 == 0 and nb_actions > 0:
                    logger.info(
                        f"⏳ Temps restant: {temps_restant:.0f}s "
                        f"({temps_restant/60:.1f} min)"
                    )
                
                # Exécuter l'action en cours
                try:
                    manoire_actuel.run()
                    nb_actions += 1
                    
                    # Petit délai entre les actions (ajustable)
                    time.sleep(0.5)
                    
                except Exception as e:
                    logger.error(f"Erreur lors de l'exécution: {e}")
                    # Continuer malgré l'erreur
                
                # Si le manoir passe fin=True pendant l'exécution, arrêter
                if manoire_actuel.fin:
                    logger.warning(
                        f"⚠️  Manoir '{manoire_actuel.nom_fenetre}' "
                        "marqué fin=True pendant l'exécution"
                    )
                    break
                
                # Si manoireNext passe à False, rester sur ce manoir
                if not manoire_actuel.manoireNext:
                    logger.info(
                        f"🔒 Manoir '{manoire_actuel.nom_fenetre}' "
                        "veut rester actif (manoireNext=False)"
                    )
                    # On ne break pas, on continue jusqu'à temps écoulé
            
            # -------- Fin du manoir --------
            logger.info(
                f"✅ Fin du cycle pour {manoire_actuel.nom_fenetre}\n"
            )
            
            # Reset de la séquence si nécessaire
            # manoire_actuel.reset()
            
            # -------- Passer au manoir suivant SI manoireNext=True --------
            if manoire_actuel.manoireNext:
                index_actuel = (index_actuel + 1) % len(manoirs)
                logger.debug(f"➡️  Passage au manoir suivant (index={index_actuel})")
            else:
                logger.info(
                    f"🔒 Reste sur le manoir actuel "
                    f"'{manoire_actuel.nom_fenetre}' (manoireNext=False)"
                )
                # On reste sur le même index
            
            # Petit délai entre les changements de manoir
            time.sleep(2)
    
    except KeyboardInterrupt:
        logger.info("\n" + "="*60)
        logger.info("🛑 Arrêt de la boucle principale (Ctrl+C)")
        logger.info("="*60)
    
    except Exception as e:
        logger.error(f"❌ Erreur fatale dans la boucle principale: {e}")
        raise


def main_simple():
    """
    Version simplifiée pour les tests - Un seul manoir
    """
    logger.info("Mode simple - Un seul manoir")
    
    manoir = Manoire()
    manoir.nom_fenetre = "Test"
    manoir.temps_alloue = 60  # 1 minute
    manoir.manoireNext = True
    
    manoirs = [manoir]  # Liste avec un seul élément
    
    # TODO: Configurer les actions
    # from ActionTest import TestActionTrue
    # manoir.sequenceActions.add(TestActionTrue(manoir))
    
    index_actuel = 0
    manoir.heure_debut = time.time()
    nb_actions = 0
    
    try:
        while True:
            manoire_actuel = manoirs[index_actuel]
            temps_ecoule = time.time() - manoire_actuel.heure_debut
            
            if temps_ecoule >= manoire_actuel.temps_alloue:
                logger.info(f"Cycle terminé ({nb_actions} actions)")
                manoire_actuel.heure_debut = time.time()
                nb_actions = 0
            
            manoire_actuel.run()
            nb_actions += 1
            time.sleep(0.5)
            
    except KeyboardInterrupt:
        logger.info("Arrêt du mode simple")


if __name__ == "__main__":
    # Lancer la boucle principale
    main()
    
    # Ou pour tester avec un seul manoir :
    # main_simple()
