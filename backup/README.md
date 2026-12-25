# Racines avant la revue des illustrations

Les 61 fichiers de `public/assets` proviennent de [la version cc95c80](https://github.com/nclsppr/racines/tree/cc95c80fbf4fbc995d94cd3791278280e0cf5164/public/assets). Cette copie comprend les 19 métiers, les six décors, les cinq bannières, les 25 versions légères et les six images de partage. Les numérisations et les documents historiques restent à leur place dans le site. Les [volumes d’origine](../archives/README.md) n’ont pas été modifiés.

## Contrôler et restaurer

Depuis la racine du dépôt, contrôler les empreintes des fichiers sauvegardés.

```sh
(cd backup && sha256sum -c SHA256SUMS)
```

Pour rétablir une gravure, recopier aussi la version légère qui porte le même nom. Pour le maçon, par exemple, les deux commandes sont les suivantes.

```sh
cp backup/public/assets/metier-14.webp public/assets/
cp backup/public/assets/v/metier-14.webp public/assets/v/
```

Pour une bannière, seul le fichier de `public/assets` est à restaurer. Le dossier `backup` reste en dehors de la publication Cloudflare et du ZIP du site.
