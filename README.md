## Calculatrice avancée & Outils de triangles
1. Une calculatrice propose des fonctionnalités avancées, notamment :
- l’enregistrement de l’historique des calculs,
- la définition de variables afin de pouvoir les réutiliser dans des expressions mathématiques,
- la gestion des opérations avec priorités.

2. Un module permettant de déterminer le type de n’importe quel triangle (équilatéral, isocèle ou scalène) après vérification de la validité du triangle à partir de ses côtés.
## Prérequis

- Python 3.7 ou supérieur

## Lancer les scripts

Ouvrez un terminal dans le dossier du projet puis :

```
python .\calculatrice_avancee.py
```

Exemple d'utilisation rapide de la calculatrice :

- Entrer une expression complète :
  - (3+5)*2 - 7/(1+1)
- Opérateurs supportés : +, -, *, /, % (modulo)
- Commandes spéciales disponibles dans l'interface :
  - `help` : afficher l'aide
  - `hist` : afficher l'historique des calculs
  - `mem`  : gestion simple de la mémoire (voir limitations) ex : "mem STO A" pour mémoriser l'ancien résultat dans A.
  - `quit` : quitter

Si vous préférez lancer le script triangle :

```
python .\Triangle_types.py
```

Le script vous demandera successivement les longueurs des côtés (AB, AC, BC) et affichera la description du triangle.


## Exemples

Calculatrice :

```
>> (3 + 5) * 2 - 7 / (1 + 1)
Résultat : 12.5
>> mem STO A
Variable A = 12.5
>> A*2
Résultat : 25
>> hist

--- Historique ---
 1. (3 + 5) * 2 - 7 / (1 + 1) = 12.5
 2. A*2 = 25
```

Triangle :

```
Longueur du côté AB : 3
Longueur du côté AC : 4
Longueur du côté BC : 5
C'est un triangle scalène rectangle.
```


## Suggestions / prochaines améliorations

- Écrire des tests unitaires (pytest) : (vous m'avez dit que c'est en ligne de commande)
- Améliorer la gestion des variables mémoire (STO) et la documentation des commandes `mem`.

## Licence

## Contribution

1. Forkez le dépôt
2. Créez une branche pour votre feature/bugfix
3. Ouvrez une PR avec une description claire et tests si possible

## Auteur
Nidhal Moussa
