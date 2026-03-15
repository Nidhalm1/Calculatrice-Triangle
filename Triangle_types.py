def saisie_cote(nom):
    while True:
        try:
            valeur = float(input(f"Longueur du côté {nom} : "))
            if valeur <= 0:
                print("Erreur : la longueur doit être positive.")
            else:
                return valeur
        except ValueError:
            print("Erreur : veuillez entrer un nombre valide.")

def est_triangle(a, b, c):
    return (a + b > c) and (a + c > b) and (b + c > a)

def type_cotes(a, b, c):
    if a == b == c:
        return "équilatéral"
    elif a == b or a == c or b == c:
        return "isocèle"
    else:
        return "scalène"

def type_angle(a, b, c):
    cotes = sorted([a, b, c])
    petit1, petit2, grand = cotes[0], cotes[1], cotes[2]

    somme_carres_petits = petit1**2 + petit2**2
    carre_grand = grand**2

    if carre_grand == somme_carres_petits:
        return "rectangle"
    elif carre_grand > somme_carres_petits:
        return "obtusangle"
    else:
        return "acutangle"

def decrire_triangle(a, b, c):
    if not est_triangle(a, b, c):
        return "Ces longueurs ne forment pas un triangle."
    type_cote = type_cotes(a, b, c)
    angle_type = type_angle(a, b, c)

    if type_cote == "équilatéral":
        return "C'est un triangle équilatéral (donc acutangle)."
    elif type_cote == "isocèle":
        return f"C'est un triangle isocèle {angle_type}."
    else: 
        return f"C'est un triangle scalène {angle_type}."

def main():
    print("Classification d'un triangle à partir de ses trois côtés.")
    ab = saisie_cote("AB")
    ac = saisie_cote("AC")
    bc = saisie_cote("BC")

    resultat = decrire_triangle(ab, ac, bc)
    print(resultat)

if __name__ == "__main__":
    main()