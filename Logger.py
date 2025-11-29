# -*- coding: utf-8 -*-
"""
Configuration du système de logging partagé
"""
import logging
import os

def reset_logger(logger):
    """Nettoie tous les handlers d'un logger"""
    for handler in logger.handlers[:]:
        logger.removeHandler(handler)
        handler.close()

# Créer le dossier pour les captures
os.makedirs("captures", exist_ok=True)

# Configuration du logger partagé
logger = logging.getLogger("app_logger")
logger.setLevel(logging.INFO)

reset_logger(logger)

# Éviter d'ajouter plusieurs fois les mêmes handlers
if not getattr(logger, "_init_done", False):
    # Handler pour fichier log
    file_handler = logging.FileHandler("journal_capture.log")
    file_handler.setLevel(logging.INFO)
    
    # Handler pour console
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.DEBUG)
    
    # Format commun
    formatter = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(message)s"
    )
    for handler in [file_handler, console_handler]:
        handler.setFormatter(formatter)
        logger.addHandler(handler)
    
    # Marquer comme configuré
    logger._init_done = True
