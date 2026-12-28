# Deux camarades sur deux photographies de Merlebach

[Voir les portraits dans Racines](https://racines.pieper.fr/#classesaintebarbe) · [La classe de Sainte-Barbe](fonds/Famille/album.md#w13) · [La communion du 9 juin 1941](fonds/Famille/album.md#w10)

**Sur chacun des deux documents, la famille a placé sous la photo de groupe un portrait de Micheline Pieper à gauche et un portrait d’Yvette Breyer à droite.** L’ordre de ces portraits est le même sur les deux pages. Dans la classe, Micheline se trouve plus à droite qu’Yvette. Une extraction des seules images du fichier Word fait perdre cette distinction.

Sur le tirage de classe, Micheline se tient en haut, à droite de la porte vitrée. Yvette est au premier rang près du milieu. Sur la photo de communion, Micheline est à gauche du groupe et Yvette à droite. Le panneau précise le lieu et la date. Les deux filles, nées à Merlebach à 48 jours d’intervalle, ont alors treize ans. Les légendes ne donnent aucune année pour la photo de classe.

En 1948, Micheline épouse Adrien Thomas. Quatre ans plus tard, Yvette épouse Willy, frère du père de Micheline. C’est ainsi que les deux camarades deviennent tante et nièce par alliance. [Les dates et les tables de mariage](Pieper-Merlebach-2026.md#adrien-thomas-de-lorne-à-la-moselle) permettent de suivre les deux foyers.

## Reproduire les repères

Vérification du 28 décembre 2026. Pour chaque page, comparer le document familial mis en page avec sa conversion en DOCX. Dans `word/document.xml`, repérer les deux portraits par leur position horizontale sur la page (`wp:anchor`), puis relever les marges de rognage (`a:srcRect`). Le premier objet du fichier W13 est le portrait situé à droite. Les coordonnées portent sur la totalité du JPEG, y compris les bandes que la vue de groupe W10 masque.

| Document | Légende du portrait | Gauche | Haut | Droite | Bas |
|---|---|---:|---:|---:|---:|
| [W13](../public/assets/photo5-0.jpeg) | Micheline Pieper | 61584 | 23165 | 30382 | 62342 |
| W13 | Yvette Breyer | 47818 | 63736 | 42298 | 13051 |
| [W10](../public/assets/photo4-0.jpeg) | Micheline Pieper | 16023 | 28291 | 79115 | 63455 |
| W10 | Yvette Breyer | 73655 | 23089 | 21586 | 69550 |

Chaque valeur est une marge sur 100 000. La largeur visible vaut 100 000 moins les deux marges latérales, la hauteur suit la même règle. Racines réutilise les tirages déjà présents dans l’album. Les deux JPEG extraits et les fichiers du site sont identiques octet pour octet.

| Fichier vérifié | Empreinte SHA-256 |
|---|---|
| W13, document familial | `e2ffeaa4460a5a6c03af1c11893391383990f02d67592cdcce868ced807e30ae` |
| W13, JPEG 1370 × 938 | `3e0abde797219d367621e7df6b629f0542a827e23da23276ec995010bb87bf41` |
| W10, document familial | `a59044087e35e5243ec8ed5efa8dda17726511b0d695043f20935a9ebb3edd66` |
| W10, JPEG 1691 × 1164 | `eeec6103bb55f643d56a7a49b80f2462363b544137d59f48f89b4a664b549f42` |

L’identification repose sur les légendes familiales. Les cadrages en restituent le sens sans constituer une seconde preuve indépendante. Les autres personnes sur les photographies restent à identifier.
