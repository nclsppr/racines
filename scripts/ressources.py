"""Consulter hors ligne le répertoire généalogique de Dan Munz."""
import argparse
import json
import unicodedata
from pathlib import Path


GIST = "https://gist.github.com/danmunz/85b7725536aed8730d5b7f25018d78c2"
MASTER = "https://mastergenealogist.org/"
ARTICLE_ATTO = "https://x.com/Cemini23/status/2137257294656426151"


def normaliser(texte):
    lettres = unicodedata.normalize("NFKD", texte.casefold())
    return "".join(c for c in lettres if not unicodedata.combining(c))


def selectionner(repertoire, options):
    groupes = {"Général": repertoire["general"]}
    tous = options.filtre and not (options.pays or options.region)
    for section, termes in (("regional_and_community", options.region), ("countries", options.pays)):
        disponibles = repertoire[section]
        if tous:
            groupes.update(disponibles)
        for terme in termes:
            noms = [nom for nom in disponibles if normaliser(terme) in normaliser(nom)]
            if not noms:
                raise ValueError(f"Groupe inconnu « {terme} ». Voir --liste.")
            groupes.update((nom, disponibles[nom]) for nom in noms)

    filtre = normaliser(options.filtre)
    portails = {}
    for groupe, entrees in groupes.items():
        for entree in entrees:
            texte = entree["source"] + " " + (entree["notes"] or "")
            if filtre in normaliser(texte):
                portails.setdefault(entree["url"], []).append((groupe, entree))
    return portails


def afficher(portails, projets):
    if not portails:
        print("Aucune ressource ne correspond à la sélection.")
        return
    references = set()
    for url, entrees in portails.items():
        print(url)
        for groupe, entree in entrees:
            langues = ", ".join(entree["language"])
            print(f"  {groupe} · {entree['source']} · {langues}")
            for champ in ("notes", "url_note"):
                if entree.get(champ):
                    print("   ", entree[champ])
            for ref in entree["references"]:
                print("    -", ref)
                references.add(ref)
        print()

    print("Transcrire les champs de l’acte et relever la cote, la vue et le numéro avant de conclure.")
    print("\nRemerciements · Source Acknowledgments")
    print("- Dan Munz ·", GIST)
    # L’article de @Cemini23 est aussi cité seul, notamment pour le portail Antenati.
    if ARTICLE_ATTO in references:
        references.add("https://youratto.com/")
    for projet in projets:
        url = projet["url"].rstrip("/")
        if url == MASTER.rstrip("/") or any(r == url or r.startswith(url + "/") for r in references):
            print("-", projet["credit"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fichier", type=Path, help="copie locale de genealogy-sources-by-country.json")
    parser.add_argument("--liste", action="store_true", help="lister les groupes disponibles")
    parser.add_argument("--pays", action="append", default=[], help="nom ou fragment, répétable")
    parser.add_argument("--region", action="append", default=[], help="région ou communauté, répétable")
    parser.add_argument("--filtre", default="", help="chercher dans les noms et notes, dans tout le "
                        "répertoire si aucun groupe n’est indiqué")
    options = parser.parse_args()
    try:
        repertoire = json.loads(options.fichier.read_text(encoding="utf-8-sig"))
        if options.liste:
            print("Général (toujours inclus)")
            for titre, section in (("Régions et communautés", "regional_and_community"),
                                   ("Pays et territoires", "countries")):
                print(f"\n{titre}")
                for nom, entrees in repertoire[section].items():
                    print(f"  {nom} ({len(entrees)})")
            return
        afficher(selectionner(repertoire, options), repertoire["metadata"]["repositories"])
    except (OSError, ValueError, KeyError, TypeError) as erreur:
        parser.error(str(erreur))


if __name__ == "__main__":
    main()
