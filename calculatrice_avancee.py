# calculatrice_avancee.py

import math
import os
import re

def addition(a, b):
    return a + b

def soustraction(a, b):
    return a - b

def multiplication(a, b):
    return a * b

def division(a, b):
    if b == 0:
        raise ZeroDivisionError("Division par zéro impossible")
    return a / b

def modulo(a, b):
    """Reste de la division entière, toujours positif."""
    if b == 0:
        raise ZeroDivisionError("Modulo par zéro impossible")
    a_int = int(a)
    b_int = int(b)
    r = a_int % b_int
    return r if r >= 0 else r + abs(b_int)

OPERATEURS = {
    '+': addition,
    '-': soustraction,
    '*': multiplication,
    '/': division,
    '%': modulo
}

PRIORITE = {
    '+': 1,
    '-': 1,
    '*': 3,
    '/': 2,
    '%': 2
}

def nettoyer_ecran():
    os.system('cls' if os.name == 'nt' else 'clear')

def afficher_aide():
    print("Opérateurs disponibles :")
    for op in OPERATEURS:
        print(f"  {op}  : {OPERATEURS[op].__name__}")
    print("  help : afficher cette aide")
    print("  quit : quitter le programme")
    print("  hist : afficher l'historique")
    print("  mem  : gérer les variables mémoire")
    print("Vous pouvez saisir une expression arithmétique complète,")
    print("par exemple : (3 + 5) * 2 - 7 / (1 + 1)")
    print("Les variables (lettre majuscule) sont autorisées si définies.")

historique = []

def ajouter_historique(entree, resultat):
    historique.append((entree, resultat))

def afficher_historique():
    if not historique:
        print("Aucun calcul en mémoire.")
    else:
        print("\n--- Historique ---")
        for i, (entree, res) in enumerate(historique, 1):
            print(f"{i:2d}. {entree} = {res}")
        print("------------------\n")

memoire = {}  # {nom: valeur}

def gerer_memoire(commande):
    """Commande 'mem' : affiche, stocke ou rappelle une variable."""
    global memoire
    if commande == 'mem':
        if not memoire:
            print("Aucune variable en mémoire.")
        else:
            print("Variables :")
            for nom, val in memoire.items():
                print(f"  {nom} = {val}")
        return

    parts = commande.split()
    if len(parts) == 3 and parts[1].upper() == 'STO':
        nom = parts[2].upper()
        if nom.isalpha() and len(nom) == 1:
            if '_' in memoire:
                memoire[nom] = memoire['_']
                print(f"Variable {nom} = {memoire[nom]}")
            else:
                print("Aucun résultat précédent à stocker.")
        else:
            print("Nom de variable invalide (utilisez une lettre).")
    elif len(parts) == 2 and parts[1].upper() == 'RCL':
        nom = parts[2].upper()
        if nom in memoire:
            return memoire[nom] 
        else:
            print(f"Variable {nom} non définie.")
            return None
    else:
        print("Sous-commandes : STO <lettre>")

def tokeniser(expr):
    tokens = []
    i = 0
    longueur = len(expr)
    while i < longueur:
        c = expr[i]
        if c.isspace():
            i += 1
            continue
        if c.isdigit() or c == '.':
            debut = i
            while i < longueur and (expr[i].isdigit() or expr[i] == '.'):
                i += 1
            token = expr[debut:i]
            if token.count('.') > 1:
                raise ValueError(f"Nombre invalide : {token}")
            tokens.append(('nombre', float(token) if '.' in token else int(token)))
            continue
        if c in '()+-*/%':
            tokens.append(('symbole', c))
            i += 1
            continue
        if c.isalpha():
            debut = i
            while i < longueur and expr[i].isalpha():
                i += 1
            token = expr[debut:i]
            tokens.append(('ident', token))
            continue
        raise ValueError(f"Caractère non reconnu : '{c}'")
    return tokens

def substituer_variables(tokens):
    nouveaux = []
    for typ, val in tokens:
        if typ == 'ident':
            if val in memoire:
                nouveaux.append(('nombre', memoire[val]))
            else:
                raise ValueError(f"Variable non définie : {val}")
        else:
            nouveaux.append((typ, val))
    return nouveaux

def infixe_vers_rpn(tokens):
    sortie = []
    pile_ops = []

    for typ, val in tokens:
        if typ == 'nombre':
            sortie.append(('nombre', val))
        elif typ == 'symbole':
            if val == '(':
                pile_ops.append(val)
            elif val == ')':
                while pile_ops and pile_ops[-1] != '(':
                    sortie.append(('symbole', pile_ops.pop()))
                if not pile_ops:
                    raise ValueError("Parenthèse fermante sans ouvrante")
                pile_ops.pop() 
            else:  
                while (pile_ops and pile_ops[-1] != '(' and
                       PRIORITE.get(pile_ops[-1], 0) >= PRIORITE[val]):
                    sortie.append(('symbole', pile_ops.pop()))
                pile_ops.append(val)
        else:
            raise ValueError(f"Type de token inattendu : {typ}")

    while pile_ops:
        op = pile_ops.pop()
        if op == '(':
            raise ValueError("Parenthèse ouvrante non refermée")
        sortie.append(('symbole', op))
    return sortie

def evaluer_rpn(tokens_rpn):
    pile = []
    for typ, val in tokens_rpn:
        if typ == 'nombre':
            pile.append(val)
        else:  # opérateur
            if len(pile) < 2:
                raise ValueError("Expression incorrecte (pas assez d'opérandes)")
            b = pile.pop()
            a = pile.pop()
            if val == '%':
                # Pour le modulo, on force les entiers
                if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
                    raise TypeError("Opérandes non numériques pour modulo")
                a = int(a)
                b = int(b)
                res = modulo(a, b)
            else:
                if val not in OPERATEURS:
                    raise ValueError(f"Opérateur inconnu : {val}")
                res = OPERATEURS[val](a, b)
            # Si le résultat est un float sans décimale, on le convertit en int pour l'affichage
            if isinstance(res, float) and res.is_integer():
                res = int(res)
            pile.append(res)
    if len(pile) != 1:
        raise ValueError("Expression incorrecte (trop d'opérandes)")
    return pile[0]

def evaluer_expression(expr):
    tokens = tokeniser(expr)
    tokens = substituer_variables(tokens)
    rpn = infixe_vers_rpn(tokens)
    return evaluer_rpn(rpn)

def main():
    nettoyer_ecran()
    print("=== Calculatrice TI-85/HP48 (version avancée) ===")
    afficher_aide()
    print("Tapez une expression arithmétique (avec parenthèses, opérateurs, variables).")
    print("Exemple : (3+5)*2 - 7/(1+1)  (les espaces sont optionnels)\n")

    while True:
        try:
            saisie = input(">> ").strip()
            if not saisie:
                continue

            if saisie.lower() == 'quit':
                print("Au revoir !")
                break
            elif saisie.lower() == 'help':
                afficher_aide()
                continue
            elif saisie.lower() == 'hist':
                afficher_historique()
                continue
            elif saisie.lower().startswith('mem'):
                gerer_memoire(saisie)
                continue
            if saisie in OPERATEURS:
                op = saisie
                try:
                    a_str = input("a : ").strip()
                    b_str = input("b : ").strip()
                    if op == '%':
                        a = int(a_str)
                        b = int(b_str)
                    else:
                        a = float(a_str)
                        b = float(b_str)
                    resultat = OPERATEURS[op](a, b)
                except ValueError:
                    print("Erreur : veuillez entrer des nombres valides.")
                    continue
                except ZeroDivisionError as e:
                    print(f"Erreur : {e}")
                    continue
                if isinstance(resultat, float) and resultat.is_integer():
                    resultat = int(resultat)
                print(f"Résultat : {resultat}")
                memoire['_'] = resultat
                ajouter_historique(f"{a} {op} {b}", resultat)
                continue

            resultat = evaluer_expression(saisie)
            print(f"Résultat : {resultat}")
            memoire['_'] = resultat
            ajouter_historique(saisie, resultat)

        except ZeroDivisionError as e:
            print(f"Erreur mathématique : {e}")
        except ValueError as e:
            print(f"Erreur de syntaxe : {e}")
        except KeyError as e:
            print(f"Erreur : opérateur inconnu {e}")
        except Exception as e:
            print(f"Erreur inattendue : {e}")

if __name__ == "__main__":
    main()