# Projet Manoire - Version Refactorisée

## 📁 Structure du projet

```
projet_refactorise/
├── manoire/
│   ├── __init__.py
│   └── initManoire.py          # Initialisation et vérifications
├── test/
│   ├── __init__.py
│   ├── ActionTest.py           # Tests d'actions
│   ├── ErreurTest.py           # Tests de gestion d'erreurs
│   ├── boutonTest.py           # Simulation de bouton pour tests
│   ├── ManoireTest.py          # Classe de test Manoire
│   ├── indexList.py            # Listes indexées pour tests
│   └── testSequenceAction.py  # Script de test principal
├── Action.py                   # Actions avec gestion d'erreurs
├── Bouton.py                   # Interactions UI (détection d'images, clics)
├── Erreur.py                   # Gestionnaires d'erreurs
├── Fenetre.py                  # Gestion des fenêtres
├── Item.py                     # Classe de base
├── Logger.py                   # Système de logging
├── Manoire.py                  # Classe principale
├── SequenceAction.py           # Gestion de séquences d'actions
└── __init__.py
```

## ✅ Corrections appliquées

### Problèmes critiques (🔴) corrigés :
1. **Encodage UTF-8** : Tous les accents réparés
2. **Méthode `run()` manquante** : Ajoutée dans `Item` avec `NotImplementedError`
3. **Incohérence `trouver_image`/`trouverImage`** : Uniformisé en `trouverImage`
4. **`isPossible()` manquante** : Gestion améliorée dans `SequenceActions`

### Problèmes importants (🟡) corrigés :
5. **Logique inversée dans `Action.execute()`** : Les erreurs sont maintenant gérées quand l'action ÉCHOUE
6. **Piège des listes mutables** : `erreursAGerer=[]` remplacé par `erreursAGerer=None`
7. **Nom de classe** : `bouton` → `Bouton` (PascalCase)
8. **Gestion d'exceptions** : `sys.exit()` remplacé par exceptions propres

### Améliorations (🟠) :
9. **Validation de types** : Ajoutée dans `SequenceActions.add()`
10. **Logs améliorés** : Niveaux appropriés (info/warning/error)
11. **Documentation** : Docstrings ajoutées partout
12. **Gestion d'erreurs** : Try/except plus robustes

## 🚀 Installation

### Dépendances requises :
```bash
pip install pyautogui opencv-python numpy pygetwindow
```

### Structure de dossiers à créer :
```bash
mkdir captures  # Pour les screenshots d'erreurs
mkdir images    # Pour les templates d'images à détecter
```

## 📝 Utilisation

### Exemple simple :
```python
from ManoireTest import ManoireTest
from ActionTest import TestActionTrue

# Créer le manoir
manoire = ManoireTest()

# Ajouter des actions
sequence = manoire.sequenceActions
sequence.add(TestActionTrue(manoire))

# Exécuter
for action in sequence:
    action.execute()
```

### Lancer les tests :
```bash
cd test
python testSequenceAction.py
```

## 📚 Classes principales

### `Item` (classe de base)
- Méthode abstraite `run()` à implémenter
- Gestion de conditions d'exécution
- Système de flags `conditionExecuter` et `executer`

### `Action` (hérite de `Item`)
- Gestion d'erreurs associées
- Logging automatique des échecs avec screenshot
- Exécution séquentielle des correctifs d'erreurs

### `Erreur` (hérite de `Item`)
- Gestionnaires d'erreurs pour les actions
- Exécution conditionnelle

### `SequenceActions`
- Gestion de séquences d'actions
- Historique limité (20 dernières actions)
- Navigation (rewind, end, delete)
- Itération facile avec `for action in sequence`

### `Bouton`
- Détection d'images à l'écran (multi-échelles)
- Clics automatisés
- Vérification de présence d'images

### `Manoire`
- Classe principale du système
- Gestion des grandes actions
- Activation de fenêtre

## 🔍 Logs

Tous les logs sont enregistrés dans :
- **Console** : DEBUG et supérieur
- **Fichier** : `journal_capture.log` (INFO et supérieur)
- **Screenshots** : `captures/capture_YYYY-MM-DD_HH-MM-SS.png`

## 🛠️ Développement

### Créer une nouvelle action :
```python
from Action import Action

class MaAction(Action):
    def condition(self):
        # Vérifier si l'action peut être exécutée
        self.conditionExecuter = True  # ou False
        return self.conditionExecuter
    
    def run(self):
        # Code de l'action
        return True  # ou False si échec
```

### Créer un gestionnaire d'erreur :
```python
from Erreur import Erreur

class MonErreur(Erreur):
    def condition(self):
        # Détecter si l'erreur est présente
        self.conditionExecuter = True  # ou False
        return self.conditionExecuter
    
    def run(self):
        # Corriger l'erreur
        return True  # si correction réussie
```

## 📋 Notes importantes

- **Toujours** implémenter `run()` dans les sous-classes d'`Item`
- **Éviter** les listes mutables comme valeurs par défaut
- **Utiliser** `logger.info/warning/error` selon la gravité
- **Tester** les actions avec `ManoireTest` avant production

## 📄 Licence

Projet personnel - Xavier

---

**Version** : 2.0 (refactorisée)
**Date** : Novembre 2025
