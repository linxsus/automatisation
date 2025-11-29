# 🏰 Système Multi-Manoirs - Documentation

## 📚 Vue d'ensemble

Le système permet de gérer plusieurs manoirs (comptes) en rotation automatique avec :
- ⏱️ **Temps alloué** par manoir (configurable)
- 🔄 **Rotation circulaire** automatique
- ⏭️ **Saut des manoirs désactivés** (fin=True)
- 🔌 **Gestion des déconnexions** et erreurs

## 🎯 Architecture

### Classe Manoire - Nouveaux attributs

```python
class Manoire:
    def __init__(self):
        # ... attributs existants
        
        # Gestion multi-manoirs
        self.manoireNext = None     # Prochain manoir (objet Manoire)
        self.temps_alloue = 300     # Temps en secondes (5 min par défaut)
        self.heure_debut = None     # Timestamp du début
        self.fin = False            # Si True, le manoir est sauté
```

### Boucle principale (main.py)

```python
while True:
    # 1. Sauter si fin=True
    if manoire_actuel.fin:
        manoire_actuel = manoire_actuel.manoireNext
        continue
    
    # 2. Activer la fenêtre
    manoire_actuel.activeFenetre()
    
    # 3. Exécuter pendant temps_alloue
    while temps_ecoule < manoire_actuel.temps_alloue:
        manoire_actuel.run()
    
    # 4. Passer au suivant
    manoire_actuel = manoire_actuel.manoireNext
```

## 🚀 Utilisation

### 1. Créer les manoirs

```python
from Manoire import Manoire

# Manoir 1
manoir1 = Manoire()
manoir1.nom_fenetre = "Compte 1"
manoir1.temps_alloue = 600  # 10 minutes
manoir1.fin = False  # Actif

# Manoir 2
manoir2 = Manoire()
manoir2.nom_fenetre = "Compte 2"
manoir2.temps_alloue = 300  # 5 minutes
manoir2.fin = False  # Actif

# Manoir 3
manoir3 = Manoire()
manoir3.nom_fenetre = "Compte 3"
manoir3.temps_alloue = 450  # 7.5 minutes
manoir3.fin = True  # Désactivé (sera sauté)
```

### 2. Créer la boucle circulaire

```python
# Chaîner les manoirs
manoir1.manoireNext = manoir2
manoir2.manoireNext = manoir3
manoir3.manoireNext = manoir1  # Boucle !

# Résultat : 1 → 2 → 3 → 1 → 2 → ...
# Mais 3 sera sauté car fin=True
```

### 3. Configurer les actions

```python
from ActionTest import TestActionTrue

# Actions pour manoir1
manoir1.sequenceActions.add([
    TestActionTrue(manoir1),
    TestActionTrue(manoir1),
])

# Actions pour manoir2
manoir2.sequenceActions.add([
    TestActionTrue(manoir2),
])
```

### 4. Lancer la boucle

```python
# Méthode 1 : Utiliser main.py
python main.py

# Méthode 2 : Dans votre code
from main import main
main()
```

## 🔌 Gestion de la déconnexion

### Créer une erreur de déconnexion

```python
from Erreur import Erreur

class ErreurDeconnexion(Erreur):
    def condition(self):
        self.conditionExecuter = True
        return self.manoire.bouton.imagePresente("deja connecter.png")
    
    def run(self):
        # Marquer le manoir pour changement
        self.manoire.fin = True
        
        # Cliquer sur OK
        pos = self.manoire.bouton.trouverImage("ok.png")
        if pos:
            self.manoire.bouton.cliquerPosition(*pos)
        
        return True
```

### Gestion automatique "fenêtre non trouvée"

**Nouveau** : Si la fenêtre d'un manoir n'est pas trouvée, il est automatiquement marqué `fin=True` !

```python
# La boucle main appelle automatiquement
manoire.activeFenetre()

# Si la fenêtre n'existe pas :
# → Log "Fenêtre non trouvée"
# → manoire.fin = True
# → La boucle passe au manoir suivant
```

**Aucun code supplémentaire nécessaire**, c'est géré automatiquement ! ✨

### Utiliser avec les actions

```python
from Action import Action

class ActionVoler(Action):
    def __init__(self, manoire):
        # Ajouter automatiquement la gestion de déconnexion
        super().__init__(manoire, erreursAGerer=[ErreurDeconnexion])
    
    def run(self):
        # Votre logique de vol
        return True
```

**Comportement** :
1. Action détecte "deja connecter.png"
2. ErreurDeconnexion met `manoire.fin = True`
3. Boucle main détecte `fin=True`
4. Boucle main passe au manoir suivant

## 📊 Flux d'exécution

```
Démarrage
    ↓
┌─────────────────────────────────────┐
│ Manoir actuel = manoir1             │
└─────────────────────────────────────┘
    ↓
┌─────────────────────────────────────┐
│ fin=True ? → OUI → Passer au suivant│
│            → NON → Continuer        │
└─────────────────────────────────────┘
    ↓
┌─────────────────────────────────────┐
│ Activer fenêtre                     │
│ Démarrer chrono                     │
└─────────────────────────────────────┘
    ↓
┌─────────────────────────────────────┐
│ Boucle d'exécution                  │
│  ├─ run()                           │
│  ├─ Temps écoulé ? → Sortir         │
│  └─ fin=True ? → Sortir             │
└─────────────────────────────────────┘
    ↓
┌─────────────────────────────────────┐
│ Passer au manoir suivant            │
│ (manoireNext)                       │
└─────────────────────────────────────┘
    ↓
    Recommencer (boucle infinie)
```

## ⚙️ Configuration avancée

### Temps variable selon l'heure

```python
import datetime

def configurer_temps_alloue(manoir, nom):
    heure = datetime.datetime.now().hour
    
    if 8 <= heure < 12:  # Matin
        manoir.temps_alloue = 600  # 10 min
    elif 12 <= heure < 18:  # Après-midi
        manoir.temps_alloue = 900  # 15 min
    else:  # Soir
        manoir.temps_alloue = 300  # 5 min
    
    logger.info(f"{nom}: {manoir.temps_alloue}s alloués")
```

### Réactiver un manoir après erreur

```python
# Dans la boucle principale ou une action
if manoir_inactif.fin:
    # Vérifier si on peut le réactiver
    temps_depuis_erreur = time.time() - manoir_inactif.timestamp_erreur
    
    if temps_depuis_erreur > 3600:  # 1 heure
        manoir_inactif.fin = False
        logger.info(f"Réactivation de {manoir_inactif.nom_fenetre}")
```

### Statistiques par manoir

```python
class Manoire:
    def __init__(self):
        # ... existant
        self.stats = {
            'actions_executees': 0,
            'temps_total': 0,
            'erreurs': 0
        }
    
    def run(self):
        # ... existant
        self.stats['actions_executees'] += 1
```

## 🎮 Exemples complets

### Exemple 1 : 3 comptes, rotation 10-5-10 minutes

```python
# Compte 1 : farming intensif
manoir1 = Manoire()
manoir1.nom_fenetre = "Compte Principal"
manoir1.temps_alloue = 600  # 10 min
manoir1.sequenceActions.add([
    ActionVoler(manoir1),
    ActionVoler(manoir1),
    ActionVoler(manoir1),
])

# Compte 2 : collecte rapide
manoir2 = Manoire()
manoir2.nom_fenetre = "Compte Alt 1"
manoir2.temps_alloue = 300  # 5 min
manoir2.sequenceActions.add([
    ActionCollecte(manoir2),
])

# Compte 3 : farming intensif
manoir3 = Manoire()
manoir3.nom_fenetre = "Compte Alt 2"
manoir3.temps_alloue = 600  # 10 min
manoir3.sequenceActions.add([
    ActionVoler(manoir3),
    ActionVoler(manoir3),
])

# Chaîner
manoir1.manoireNext = manoir2
manoir2.manoireNext = manoir3
manoir3.manoireNext = manoir1

# Lancer
main()
```

### Exemple 2 : Désactiver un compte le week-end

```python
import datetime

def est_weekend():
    return datetime.datetime.now().weekday() >= 5

# Dans la configuration
manoir_travail = Manoire()
manoir_travail.nom_fenetre = "Compte Bureau"
manoir_travail.fin = est_weekend()  # Désactivé le week-end
```

## 🐛 Débogage

### Logs de la boucle

```python
# La boucle main log automatiquement :
# - ⏭️  Manoir ignoré (fin=True)
# - 🎮 Démarrage du manoir
# - ⏱️  Temps alloué
# - ⏰ Temps écoulé
# - ⚠️  Erreurs détectées
# - ✅ Fin du cycle
```

### Vérifier l'état

```python
# État d'un manoir
logger.info(f"Manoir: {manoir.nom_fenetre}")
logger.info(f"  Actif: {not manoir.fin}")
logger.info(f"  Temps alloué: {manoir.temps_alloue}s")
logger.info(f"  Suivant: {manoir.manoireNext.nom_fenetre}")
```

## ⚠️ Points d'attention

1. **Toujours créer une boucle circulaire**
   ```python
   # ✅ BON
   m1.manoireNext = m2
   m2.manoireNext = m1
   
   # ❌ MAUVAIS (crash si manoireNext=None)
   m1.manoireNext = m2
   # m2.manoireNext oublié !
   ```

2. **fin=True est temporaire**
   - Utilisé pour sauter un manoir
   - Peut être remis à False pour réactiver
   - La boucle ne s'arrête jamais (Ctrl+C pour arrêter)

3. **Temps alloué minimum**
   - Minimum recommandé : 60 secondes
   - Trop court = changements fréquents = inefficace

4. **Activation de fenêtre**
   - Peut échouer si fenêtre fermée
   - La boucle passe automatiquement au suivant

## 📋 Checklist de configuration

- [ ] Créer tous les manoirs
- [ ] Définir `nom_fenetre` pour chacun
- [ ] Définir `temps_alloue` pour chacun
- [ ] Chaîner avec `manoireNext` (boucle circulaire)
- [ ] Configurer les actions (`sequenceActions.add`)
- [ ] Ajouter gestion déconnexion si nécessaire
- [ ] Tester avec un seul manoir d'abord
- [ ] Lancer avec `main()`

## 🎯 Résumé

**Avant** : Un seul manoir, pas de rotation
**Après** : Multi-manoirs avec rotation automatique !

- ✅ Rotation circulaire automatique
- ✅ Temps configurable par manoir
- ✅ Désactivation temporaire (fin=True)
- ✅ Gestion déconnexion intégrée
- ✅ Logs détaillés

---

Voir `test/exempleMultiManoir.py` pour plus d'exemples ! 🚀
