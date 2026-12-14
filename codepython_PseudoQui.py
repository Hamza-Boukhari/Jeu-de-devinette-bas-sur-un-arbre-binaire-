"""PseudoQui : jeu de devinette d'animaux avec un arbre binaire de decision."""

import unicodedata


class Noeud:
    """Une question (noeud interne) ou un animal (feuille)."""

    def __init__(self, texte, oui=None, non=None):
        self.texte = texte
        self.oui = oui
        self.non = non
        self.est_feuille = oui is None and non is None


def arbre_initial():
    """Quelques animaux de depart (exemples modifiables)."""
    return Noeud(
        "Est-ce un mammifère ?",
        oui=Noeud("Vit-il dans l'eau ?", oui=Noeud("dauphin"), non=Noeud("chat")),
        non=Noeud("Peut-il voler ?", oui=Noeud("aigle"), non=Noeud("serpent")),
    )


# ---------- Saisies ----------
def normaliser(texte):
    """Minuscules, sans accents ni espaces inutiles."""
    texte = unicodedata.normalize("NFD", texte.strip().lower())
    return "".join(c for c in texte if unicodedata.category(c) != "Mn")


def demander_oui_non(question):
    while True:
        reponse = normaliser(input(f"{question} (oui/non) : "))
        if reponse in ("oui", "o"):
            return True
        if reponse in ("non", "n"):
            return False
        print("Répondez par oui ou non.")


def demander_texte(question):
    while True:
        texte = " ".join(input(f"{question} : ").split())
        if texte:
            return texte
        print("La réponse ne peut pas être vide.")


# ---------- Jeu et apprentissage ----------
def apprendre(feuille, animal, question, reponse_nouvel_animal):
    """Transforme une feuille en question avec deux nouvelles feuilles. O(1)."""
    ancien = Noeud(feuille.texte)  # on garde l'animal initial
    nouveau = Noeud(animal)
    feuille.texte = question
    feuille.est_feuille = False
    if reponse_nouvel_animal:
        feuille.oui, feuille.non = nouveau, ancien
    else:
        feuille.oui, feuille.non = ancien, nouveau


def jouer(racine):
    """Descend dans l'arbre jusqu'a une feuille (parcours iteratif, O(h))."""
    print("\nPensez à un animal...")
    noeud = racine
    while not noeud.est_feuille:
        noeud = noeud.oui if demander_oui_non(noeud.texte) else noeud.non

    if demander_oui_non(f"Est-ce : {noeud.texte} ?"):
        print("Trouvé !")
        return

    animal = demander_texte("Quel était votre animal")
    if normaliser(animal) == normaliser(noeud.texte):
        print("C'était donc bien ma proposition !")
        return
    question = demander_texte(
        f"Posez une question qui distingue « {animal} » de « {noeud.texte} »"
    )
    reponse = demander_oui_non(f"Pour « {animal} », quelle est la réponse ?")
    apprendre(noeud, animal, question, reponse)
    print("Merci, j'ai appris un nouvel animal.")


# ---------- Affichage et statistiques (recursifs) ----------
def afficher(noeud, prefixe="", etiquette=""):
    print(f"{prefixe}{etiquette}{noeud.texte}")
    if not noeud.est_feuille:
        afficher(noeud.oui, prefixe + "    ", "[oui] ")
        afficher(noeud.non, prefixe + "    ", "[non] ")


def hauteur(noeud):
    if noeud.est_feuille:
        return 0
    return 1 + max(hauteur(noeud.oui), hauteur(noeud.non))


def nombre_noeuds(noeud):
    if noeud.est_feuille:
        return 1
    return 1 + nombre_noeuds(noeud.oui) + nombre_noeuds(noeud.non)


def profondeurs_feuilles(noeud, profondeur=0):
    if noeud.est_feuille:
        return [profondeur]
    return (profondeurs_feuilles(noeud.oui, profondeur + 1)
            + profondeurs_feuilles(noeud.non, profondeur + 1))


def afficher_statistiques(racine):
    profondeurs = profondeurs_feuilles(racine)
    print(f"Animaux connus     : {len(profondeurs)}")
    print(f"Nombre de noeuds   : {nombre_noeuds(racine)}")
    print(f"Hauteur            : {hauteur(racine)}")
    print(f"Profondeur moyenne : {sum(profondeurs) / len(profondeurs):.2f}")


# ---------- Menu ----------
def menu():
    racine = arbre_initial()
    while True:
        print("\n=== PseudoQui ===")
        print("1. Jouer\n2. Afficher l'arbre\n3. Statistiques\n4. Quitter")
        choix = input("Votre choix : ").strip()
        if choix == "1":
            jouer(racine)
        elif choix == "2":
            afficher(racine)
        elif choix == "3":
            afficher_statistiques(racine)
        elif choix == "4":
            print("Au revoir !")
            break
        else:
            print("Choix invalide.")


if __name__ == "__main__":
    try:
        menu()
    except (KeyboardInterrupt, EOFError):
        print("\nAu revoir !")