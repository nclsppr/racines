# Racines

Arbre généalogique de la famille Pieper et Leydinger.

## Site statique

Le dossier `public` contient tout le site. Aucun service applicatif, outil de compilation ou CDN nécessaire. Ouvrir `public/index.html` ou lancer un serveur local avec `python3 -m http.server 8080 --directory public --bind 127.0.0.1`.

## Hébergement Cloudflare Pages

Connecter le dépôt GitHub à Pages. Choisir la branche `main`, « Aucun » pour le cadre, laisser la commande de compilation vide et définir le répertoire de sortie sur `public`. Ajouter les deux domaines personnalisés depuis le tableau de bord du projet après le déploiement.

- racines.pieper.fr
- racines.nicolaspieper.com

Vérifier le DNS et les certificats des deux domaines dans Pages. Un nom personnalisé doit être ajouté au projet avant de pointer son DNS vers Pages.

## Sources

Les fiches distinguent l’état civil, les documents de famille, les témoignages et les arbres publiés. Plusieurs branches restent des pistes. Pour les sources, les précautions de lecture et les licences des bibliothèques, voir « Méthode et crédits » dans le site. Les illustrations de métiers et paysages sont générées par IA. Les photographies proviennent de documents familiaux.

Ce dépôt est public. Les consignes aux robots ne constituent pas une protection d’accès. Conserver les actes d’état civil et la correspondance originale en dehors du dépôt.
