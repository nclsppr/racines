# Racines

Arbre généalogique de la famille Pieper et Leydinger.

## Site statique

Le dossier `public` contient tout le site. Aucun service applicatif, outil de compilation ou CDN nécessaire. Ouvrir `public/index.html` ou lancer un serveur local avec `python3 -m http.server 8080 --directory public --bind 127.0.0.1`.

## Hébergement Cloudflare

Les fichiers de `public` sont destinés à Cloudflare Workers Static Assets. Le projet `racines` sert uniquement des fichiers statiques. Chaque push sur `main` lance [la publication GitHub Actions](.github/workflows/publier.yml), sans approbation manuelle. Seul `public/` est envoyé au Worker. Le workflow vérifie ensuite le contenu de `data.js` sur les deux domaines. Pour relancer une publication, choisir la branche `main` dans [Actions](https://github.com/nclsppr/racines/actions/workflows/publier.yml).

Le nom du Worker est défini dans `cloudflare.config.ts`. GitHub Actions utilise la variable `CLOUDFLARE_ACCOUNT_ID` et le secret `CLOUDFLARE_API_TOKEN`, limité à ce Worker. Les domaines restent configurés dans Cloudflare. Pour vérifier le contenu avant envoi en local, lancer `npx --yes cf@1.4.0 deploy public --dry-run`.

- https://racines.pieper.fr
- https://racines.nicolaspieper.com

Le fichier `data.js` réunit les ascendants, sources, positions géographiques et courriers. Les liens parentaux réels se lisent dans `father` et `mother`, car certaines personnes ont plusieurs chemins dans l’arbre. Les proches, scènes et légendes de photos se trouvent dans `pages.js`. Les fichiers `fan.js` et `threeview.js` assurent le dessin, les interactions sont dans `events.js`. Les licences des polices et de Three.js sont dans `assets`.

## Exports et sauvegarde

- [Index des 109 références](SOURCES.md) et [correspondances entre sources et personnes](exports/sources.csv)
- [Fichier GEDCOM](exports/Racines-Pieper.ged) avec 538 personnes et les liens de parenté
- [Notes de recherche et illustrations originales](archives/README.md)

Les scripts utilisent la bibliothèque standard de Python 3.9 ou ultérieur. Depuis la racine du dépôt, `python3 scripts/hors-ligne.py` produit le fichier autonome et le ZIP statique dans `dist`. La commande `python3 scripts/export.py` reconstitue le GEDCOM à partir des données et des compléments familiaux conservés dans le script. En cas de mise à jour des fratries, vérifier les deux endroits.

## Sources

Les fiches distinguent l’état civil, les documents de famille, les témoignages et les arbres publiés. Plusieurs branches restent des pistes. Pour les sources, les précautions de lecture et les licences des bibliothèques, voir « Méthode et crédits » dans le site. Les illustrations de métiers et paysages sont générées par IA. Les photographies proviennent de documents familiaux.

Ce dépôt est public. Les consignes aux robots ne constituent pas une protection d’accès. Conserver les actes d’état civil et la correspondance originale en dehors du dépôt.

