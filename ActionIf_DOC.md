# Documentation ActionIf

## 📚 Vue d'ensemble

Le module `ActionIf` fournit trois classes pour gérer des actions conditionnelles :

1. **ActionIf** : Action if/then/else classique
2. **ActionIfElse** : Alias simplifié d'ActionIf
3. **ActionSwitch** : Switch/case pour gérer plusieurs branches

## 🎯 ActionIf - Condition simple

### Utilisation avec fonction

```python
from ActionIf import ActionIf

def ma_condition(manoire):
    return manoire.bouton.imagePresente("erreur.png")

action = ActionIf(
    manoire,
    condition_func=ma_condition,
    actions_si_vrai=[Action1(manoire), Action2(manoire)],
    actions_si_faux=[Action3(manoire)]
)

manoire.sequenceActions.add(action)
```

### Utilisation avec sous-classe

```python
class ActionIfErreurPresente(ActionIf):
    def condition(self):
        self.conditionExecuter = True
        return self.manoire.bouton.imagePresente("erreur.png")

action = ActionIfErreurPresente(
    manoire,
    actions_si_vrai=[ActionCorrigerErreur(manoire)],
    actions_si_faux=[]
)
```

## 🎯 ActionIfElse - Syntaxe simplifiée

Même chose que ActionIf mais avec des noms de paramètres plus clairs :

```python
from ActionIf import ActionIfElse

action = ActionIfElse(
    manoire,
    condition_func=lambda m: m.bouton.imagePresente("menu.png"),
    actions_if=[ActionOuvrirMenu(manoire)],
    actions_else=[ActionFermerMenu(manoire)]
)
```

## 🎯 ActionSwitch - Switch/Case

Pour gérer plusieurs branches selon une valeur :

```python
from ActionIf import ActionSwitch

def detecter_etat(manoire):
    if manoire.bouton.imagePresente("menu.png"):
        return "menu"
    elif manoire.bouton.imagePresente("jeu.png"):
        return "jeu"
    return "inconnu"

action = ActionSwitch(
    manoire,
    selector_func=detecter_etat,
    cases={
        "menu": [Action1(manoire), Action2(manoire)],
        "jeu": [Action3(manoire)],
        "default": [ActionRetour(manoire)]  # Si aucune correspondance
    }
)
```

## 📋 Paramètres

### ActionIf

- `manoire` : Instance de Manoire (obligatoire)
- `condition_func` : Fonction qui retourne bool (optionnel)
- `actions_si_vrai` : Liste d'actions si condition=True
- `actions_si_faux` : Liste d'actions si condition=False
- `position_insertion` : Où insérer les actions (None = après action courante)
- `erreursAGerer` : Gestionnaires d'erreurs

### ActionSwitch

- `manoire` : Instance de Manoire (obligatoire)
- `selector_func` : Fonction qui retourne une clé (string)
- `cases` : Dict {clé: [liste d'actions]}
- `position_insertion` : Où insérer les actions
- `erreursAGerer` : Gestionnaires d'erreurs

## 💡 Cas d'usage

### 1. Gérer une erreur

```python
class ActionGererErreurEnergie(ActionIf):
    def __init__(self, manoire):
        super().__init__(
            manoire,
            actions_si_vrai=[ActionUtiliserPotion(manoire)],
            actions_si_faux=[]
        )
    
    def condition(self):
        self.conditionExecuter = True
        return self.manoire.bouton.imagePresente("energy.png")
```

### 2. Navigation selon l'écran

```python
def detecter_ecran(manoire):
    if manoire.bouton.imagePresente("carte.png"):
        return "carte"
    elif manoire.bouton.imagePresente("combat.png"):
        return "combat"
    return "menu"

action = ActionSwitch(
    manoire,
    selector_func=detecter_ecran,
    cases={
        "carte": [ActionExplorer(manoire)],
        "combat": [ActionAttaquer(manoire)],
        "menu": [ActionOuvrirCarte(manoire)]
    }
)
```

### 3. Imbrication de conditions

```python
# Condition 1 : Vérifier la batterie
action_if_batterie = ActionIf(
    manoire,
    condition_func=lambda m: batterie_ok(),
    actions_si_vrai=[
        # Condition 2 : Si batterie OK, vérifier connexion
        ActionIf(
            manoire,
            condition_func=lambda m: connexion_ok(),
            actions_si_vrai=[ActionJouer(manoire)],
            actions_si_faux=[ActionModeHorsLigne(manoire)]
        )
    ],
    actions_si_faux=[ActionRecharger(manoire)]
)
```

### 4. Condition basée sur plusieurs images

```python
class ActionIfEtatComplet(ActionIf):
    def condition(self):
        self.conditionExecuter = True
        
        # Vérifier plusieurs conditions
        a = self.manoire.bouton.imagePresente("ok.png")
        b = self.manoire.bouton.imagePresente("ready.png")
        c = not self.manoire.bouton.imagePresente("error.png")
        
        return a and b and c
```

## ⚙️ Fonctionnement interne

1. L'ActionIf est ajoutée à la séquence normale
2. Quand elle s'exécute :
   - Elle évalue la condition
   - Elle ajoute les actions appropriées à la séquence
   - Les nouvelles actions seront exécutées dans les itérations suivantes

## 🎨 Exemples complets

Voir le fichier `test/testActionIf.py` pour 6 exemples détaillés :

1. ActionIf avec fonction
2. ActionIf avec sous-classe
3. ActionIfElse (syntaxe simplifiée)
4. ActionSwitch (switch/case)
5. Imbrication d'ActionIf
6. Cas d'usage réel (gestion énergie)

## ⚠️ Bonnes pratiques

1. **Garder les conditions simples** : Plus c'est simple, plus c'est maintenable
2. **Éviter les conditions lourdes** : Si ça prend du temps, mettre en cache
3. **Logger les décisions** : Activer les logs pour débugger
4. **Limiter l'imbrication** : Max 2-3 niveaux
5. **Utiliser des sous-classes** : Plus propre que des lambdas complexes

## 🐛 Débogage

Pour voir ce qui se passe :

```python
from Logger import logger
logger.setLevel(logging.DEBUG)

# Les ActionIf vont maintenant logger:
# - La condition évaluée (True/False)
# - Le nombre d'actions ajoutées
# - La position d'insertion
```

## 🔄 Différences avec if Python normal

| Python normal | ActionIf |
|--------------|----------|
| Exécution immédiate | Ajout à la séquence |
| Statique | Dynamique |
| Pas de log | Log automatique |
| Pas de gestion d'erreur | Avec erreursAGerer |
| Pas de répétition | Peut être réutilisé |

## 🚀 Aller plus loin

### Créer un ActionWhile

```python
class ActionWhile(Action):
    def __init__(self, manoire, condition_func, actions_loop, max_iterations=100):
        super().__init__(manoire)
        self.condition_func = condition_func
        self.actions_loop = actions_loop
        self.max_iterations = max_iterations
        self.iterations = 0
    
    def run(self):
        self.iterations = 0
        while self.condition_func(self.manoire) and self.iterations < self.max_iterations:
            # Ajouter les actions de la boucle
            self.manoire.sequenceActions.add(self.actions_loop)
            # Ajouter cette action à nouveau (récursion)
            self.manoire.sequenceActions.add(self)
            self.iterations += 1
            return True  # Sortir pour laisser les actions s'exécuter
        return True
```

### Créer un ActionRepeat

```python
class ActionRepeat(Action):
    def __init__(self, manoire, actions, nb_fois):
        super().__init__(manoire)
        self.actions = actions
        self.nb_fois = nb_fois
    
    def run(self):
        for _ in range(self.nb_fois):
            self.manoire.sequenceActions.add(self.actions)
        return True
```

---

Bon développement ! 🎮
