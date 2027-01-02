let civic='https://www.freyming-merlebach.fr/',forbach='https://www.forbach.fr/fr/cnie-passeport-etat-civil-population/extrait-d-acte-de-deces_-fo.html',saar='https://www.saarlouis.de/leben-in-saarlouis/kultur/stadtarchiv/';
const requests=[
 [52,'Siersthal · Moselle','Le mariage de Vincent Rimlinger en 1735','Vérifier l’origine du marié, les noms de ses parents et les témoins. Le Cercle généalogique de Metz recense les registres de Siersthal sous le numéro de microfilm 626 071.','Archives départementales de la Moselle',S.LF14A.url],
 [50,'Dudweiler · Sarrebruck','Naissance et décès de Nikolaus Breyer','Sulzbach, 1ᵉʳ septembre 1821 et 1ᵉʳ mars 1865. De 1799 à 1865, ces actes étaient tenus à Dudweiler. La naissance nommera ses parents.','Stadtarchiv Saarbrücken',S.DUD1.url],
 [51,'Sarrelouis · Allemagne','Le mariage de 1821 et la ville de 1846','Demander le mariage de Claude Alexandre Müller et Marie Catherine Egless, puis les foyers Pieper et Müller dans la liste des habitants, cote B 03. 04.3.','stadtarchiv@saarlouis.de',saar],
 [43,'Rombas · Moselle','Peter Leidinger, né en 1909','Vérifier ses prénoms et les éventuelles mentions en marge de l’acte n° 113.','État civil de Rombas',S.RMB3.url],
 [44,'Dieuze · Moselle','Les trois naissances Crouvoisier','Chercher la filiation de Marie-Thérèse, François Laurent et Roland Alfred.','État civil de Dieuze',S.CRM1.url],
 [45,'Bouzonville · Moselle','François Laurent en 1944','Retrouver l’inscription n° 12 de 1953 au registre des décès.','État civil de Bouzonville',S.CRM2.url],
 [46,'Seltz · Bas-Rhin','Roger Joseph en 1924','Vérifier les parents et leur domicile dans l’acte n° 21.','État civil de Seltz',S.CRM3.url],
 [47,'Dauendorf · Bas-Rhin','Les parents d’Odette','Vérifier son dernier prénom et le nom de sa mère dans le décès n° 29.','État civil de Dauendorf',S.CRM4.url],
 [48,'Caen · Calvados','Le dossier de François Laurent','Retrouver les pièces du dossier de victime civile AC 21 P 329660. Le texte peut être repris dans le formulaire du service.','Service historique de la Défense',S.CRM5.url],
 [41,'Carling · Moselle','Le mariage de Marie Rose Moser','Vérifier si le décès du 2 avril 2008 donne le nom de Pierre Jean Leydinger.','État civil de Carling',S.MOS3.url],
 [42,'Schmelz · Sarre','Les deux générations des Heck','Retrouver les parents de Peter et vérifier si Eva est sa fille dans les registres de Bettingen et Limbach.','Historischer Verein Schmelz',S.HVS6.url],
 [39,'Saint-Avold · Moselle','Les filiations Mundanjohl et Muller','Comparer les noms des parents de Guillaume Auguste, de Marguerite Julie et d’Ambroise dans les actes de décès.','État civil de Saint-Avold',S.SAVK1.url],
 [40,'Thannenkirch · Haut-Rhin','Les deux dates de Jean Joseph Fluck','Rechercher une mention du mariage avec Marguerite Muller en marge de la naissance de juin 1906.','Mairie de Thannenkirch',S.FLU69.url],
 [36,'Holz · Sarre','La naissance de Christian Breyer en 1858','Chercher le mariage de Nikolaus Breyer et de Maria Langenfeld en 1852 et vérifier la naissance de Christian le 31 octobre 1858.','État civil de Heusweiler',S.HSB1.url],
 [37,'Wadgassen · Sarre','Deux mariages et la naissance de Joséphine','Rechercher Joséphine en 1867, son mariage en 1885 et celui de ses parents en 1862. Quel frère Forster était son grand-père ?','État civil de Wadgassen',S.WDB1.url],
 [38,'Creutzwald · Moselle','Les parents et le conjoint de Juliette Breyer','Décès du 3 juillet 2008, n° 90. Comparer les noms à ceux du dossier de naturalisation et du mariage de 1946.','État civil de Creutzwald',S.JULC1.url],
 [33,'Saarwellingen · Sarre','Le mariage de Jakob Mohr et Anna Weis','Comparer la date du registre principal à celle de la certification du double n° 4. Comparer la filiation de 1882 avec la naissance n° 52 de 1858 et rechercher le devenir de l’enfant de 1831, n° 46.','État civil de Saarwellingen',S.SWM1.url],
 [34,'Püttlingen · Sarre','La naissance de Margareta Mohr','Vérifier le jour de septembre 1883 et le domicile des parents. Retrouver la table des naissances pour Émile Pierre Leydinger.','État civil de Püttlingen',S.PUM1.url],
 [35,'Pflugscheid · Sarre','Les décès d’Anna Weis et de Jakob Mohr','Vérifier le décès n° 64/1937 et celui d’Anna en 1933, puis identifier les déclarants.','État civil de Riegelsberg',S.RIE1.url],
 [32,'Vaudreching · Moselle','La naissance de Christian Breyer','Le 14 avril 1905, n° 5 à Wallerchen. Comparer les noms des parents à ceux de Guillaume et relever les mariages en marge.','Mairie de Vaudreching',S.BRV4.url],
 [31,'Saint-Julien-lès-Metz · Archives de la Moselle','Les sept enfants de Marguerite Mohr','Le fonds 1675 W de la médaille de la Famille française pourrait donner les noms des enfants. Les listes de 1931 et 1949 comptent sept enfants à Freyming.','Archives départementales de la Moselle',S.LF14A.url],
 [30,'Metz · Archives municipales','Emma Louise Marie, le 24 septembre 1926','Naissance sous Walter et Flaus dans la table de Metz. Vérifier le numéro, la filiation et les mentions marginales.','Archives municipales de Metz',S.EMF7.url],
 [29,'Berghaupten · Allemagne','Les naissances de Louise et de Rose Walter','Rechercher Luise en 1905 et Rosa en 1908. Les deux filles pourraient être nées à Berghaupten de Georg Walter et Anna Wußler.','Standesamt Berghaupten',S.BHU10.url],
 [27,'Völklingen · Allemagne','Rose Walter est-elle née à Großrosseln ?','Ancienne piste en Sarre pour la naissance de 1908. Les recherches sur les deux filles orientent d’abord vers Berghaupten.','standesamt@voelklingen.de',S.VK1.url],
 [28,'Saint-Avold · CAITM','La fiche du mineur Guillaume Breyer','Chercher une fiche familiale mise à jour après la naissance d’Yvette, un portrait ou des affectations de logement.','archives@moselle.fr',S.HBL3.url],
 [26,'Freyming-Merlebach','Le mariage de Chrétien Breyer en 1936','Mariage n° 29 à Freyming. Vérifier le nom des parents et une éventuelle union antérieure.','État civil de Freyming-Merlebach',civic],
 [25,'Freyming-Merlebach','Les parents de Sophie à sa naissance','Merlebach, 19 avril 1913. Vérifier la graphie du nom de la mère et le domicile des parents.','État civil de Freyming-Merlebach',civic],
 [17,'Forbach','La filiation d’Irène Hewener née Leydinger','Décès n° 86 du 16 février 2015. Comparer les noms des parents à ceux de Lucien.','État civil de Forbach',forbach],
 [16,'Poitiers · Archives de la Vienne','Merlebach et les évacués de 1939','Comparer les deux dossiers Nicolas Kupper, puis vérifier les foyers Breyer, Walter et Leidinger.','Archives départementales de la Vienne',S.EV5.url],
 [8,'Freyming-Merlebach','Naissance d’Yvette Breyer','Merlebach, n° 24 du 30 janvier 1928. La table donne le prénom Ivette.','03 87 29 69 60',civic+'Votre-mairie/Vos-demarches/Etat-Civil-Population-Elections/Naissances.html'],
 [0,'Forbach','Parents d’Yvette Breyer','Décès du 16 octobre 1997, acte n° 379. Comparer les noms des parents à la naissance.','03 87 84 31 33',forbach],
 [1,'Freyming-Merlebach','Naissance de Lucien et mariage de Willy','Merlebach, naissance n° 116 de 1936 et mariage n° 80 de 1952.','03 87 29 69 60',civic],
 [12,'Freyming-Merlebach','Mariage Leydinger et Walter','Freyming, acte n° 50 du 22 août 1928. Rechercher les quatre parents des époux.','État civil de Freyming-Merlebach',civic],
 [20,'Freyming-Merlebach','Pierre Jean Leydinger et Marie Rose Moser','Comparer la naissance n° 248 de 1928 et le mariage n° 104 de 1949 à Freyming.','État civil de Freyming-Merlebach',civic],
 [21,'Creutzwald','Quel âge avait Gilbert Leydinger ?','Décès n° 18 du 23 mars 1935. Relever son âge et ses parents.','État civil de Creutzwald','https://www.creutzwald.fr/'],
 [22,'Freyming-Merlebach','Les parents de Sophie Walter','Merlebach, mariage n° 33 du 2 juillet 1932. Comparer les parents de Sophie et de Rose.','État civil de Freyming-Merlebach',civic],
 [23,'Forbach','La filiation d’Anne Rose Pister née Leydinger','Décès n° 101 du 16 février 2025. Comparer avec les parents de Lucien.','État civil de Forbach',forbach],
 [24,'Freyming-Merlebach','Les parents d’Alfred Walter','Décès n° 361 du 7 décembre 2008. Comparer ses parents à ceux de Rose.','État civil de Freyming-Merlebach',civic],
 [13,'Fos-sur-Mer','Décès de Patrick Leydinger','Acte n° 113 du 26 novembre 2019. Vérifier les noms complets de ses parents.','État civil de Fos-sur-Mer','https://www.fossurmer.fr/'],
 [14,'Commune du mariage','Mariage de Lucien et Liliane','Relever d’abord la commune et la date en marge de la naissance de Lucien ou dans le livret de famille.','État civil de la commune à préciser','https://www.service-public.fr/particuliers/vosdroits/F1432'],
 [2,'Freyming-Merlebach','La stèle Leydinger et Walter','Confirmer les prénoms et les dates dans le registre du cimetière de Hochwald.','03 87 29 69 60',S.T2.url],
 [10,'Saint-Avold · CAITM','Le sauvetage de Lucien','Demander le rapport du sauvetage des 10 et 11 avril 1962 aux archives industrielles et techniques.','archives@moselle.fr',S.R5.url],
 [3,'Sarreguemines','Mariage Pieper et Muller','Acte du 8 février 1901 et mentions de filiation.','archives.municipales@mairie-sarreguemines.fr','https://www.sarreguemines.fr/page/28-archives-municipales'],
 [4,'Sarrelouis · Allemagne','Naissance d’Auguste','Demande en allemand aux archives municipales pour le 10 mars 1866.','stadtarchiv@saarlouis.de',saar],
 [11,'Sarrelouis · Allemagne','Mariage de Joachim et Suzanne','Demander les annexes de l’acte du 19 juillet 1820 pour vérifier les origines de Joachim.','stadtarchiv@saarlouis.de',saar],
 [9,'Lenzen · Allemagne','Baptême de Joachim','Comparer les deux registres de Sainte-Catherine en janvier et juin 1793. La table des baptêmes est lacunaire. Les images Archion nécessitent un abonnement. Le texte en allemand est destiné à un chercheur sur place, les archives ne font pas la recherche.','Cotes 24139/1 et 24138',S.P11.url],
 [49,'Saint-Avold · Archives municipales','Qui est la mère de Pierre Muller ?','Comparer le mariage du 29 avril 1815 et le décès du 31 juillet 1860 au matricule du cloutier de Morsbach.','Archives municipales de Saint-Avold',S.SAVM1.url],
 [5,'Freyming-Merlebach','Henri Müller et Marie Dorr','Vérifier leurs décès en 1911 et 1920 et les professions inscrites.','03 87 29 69 60',civic],
 [6,'Riedseltz','Mariage Crouvoisier et Hubsch','Consulter l’acte n° 6 du 22 mai 1923 pour relever les témoins et vérifier les prénoms complets des époux.','État civil de Riedseltz','https://www.service-public.fr/particuliers/vosdroits/F1432'],
 [15,'Juvelize','Les enfants Crouvoisier et les époux Robert','Contrôler trois naissances et deux décès dans les registres de Juvelize.','Mairie de Juvelize','https://lannuaire.service-public.gouv.fr/grand-est/moselle/51398bb3-bc43-4479-92c1-2bdcb518dcd8'],
 [18,'Duisbourg · Allemagne','Naissance de Guillaume Breyer','Hamborn, le 22 août 1897. Comparer le baptême n° 544 aux fonds 315 et 316 de l’état civil.','Stadtarchiv Duisburg',S.DU3.url],
 [19,'Pierrefitte-sur-Seine','Le dossier Breyer–Kupper','BB/11/9444, n° 15270 X 26. Les deux décrets du 5 janvier 1927 renvoient au même dossier.','Archives nationales',S.AN7.url],
 [7,'Forbach','Décès de Gérard','Acte n° 375 du 23 août 2016.','03 87 84 31 33',forbach]];
data.letters.push(`Objet — Fonds des Houillères de Lorraine, sauvetage de Merlebach, avril 1962

Madame, Monsieur,

Mon grand-père Lucien Armand Leydinger, né le 30 août 1936 à Merlebach, a été secouru avec René Pfeiffer le 11 avril 1962 au puits Reumaux à Merlebach, à l’étage 686, veine 2 ouest. Le récit paru en février 2015 dans Le Républicain Lorrain indique vingt-six heures sous terre.

Le fonds des Houillères du bassin de Lorraine conserve-t-il un rapport d’accident ou un registre des sauvetages qui permettrait de vérifier les horaires de l’éboulement du 10 avril et de la remontée du 11 avril ? Pourriez-vous m’indiquer sa cote ainsi que les conditions de consultation du dossier de carrière de mon grand-père ?

La cote 1351 CAITM ou les revues de presse 2228 à 2237 CAITM contiennent-elles un dossier pour ces dates, notamment une photographie légendée qui permettrait de donner un prénom au frère mineur de Lucien venu l’accueillir ?

Merci de me prévenir avant toute reproduction payante.

Bien cordialement,
Nicolas Pieper`,`Betreff — Heirat Pieper und Michel am 19. Juli 1820 in Saarlouis

Sehr geehrte Damen und Herren,

für meine Familienforschung suche ich die Heiratsurkunde von Johann Joachim Friedrich Balthasar Pieper und Suzanne Michel, vermutlich vom 19. Juli 1820 in Saarlouis.

Der Name des Bräutigams könnte auch als Piper, die Vornamen als Joachim Friderich Baltazar eingetragen sein. Als Geburtsort wird Lenzen an der Elbe vermutet. Die Angaben zum Geburtsdatum weichen voneinander ab (6. Januar oder 6. Juni 1793).

Sind die Heiratsbeilagen erhalten, insbesondere ein Geburts- oder Taufschein des Bräutigams oder die Einwilligung seiner Eltern? Ich suche die vollständigen Namen, Berufe und Wohnorte der Eltern sowie gegebenenfalls Hinweise auf ihren Tod. Auch die Namen der Trauzeugen wären hilfreich.

Könnten Sie mir bitte die Signatur und die Bedingungen für eine digitale Kopie mitteilen? Bitte kontaktieren Sie mich vorab, falls Kosten entstehen.

Mit freundlichen Grüßen
Nicolas Pieper`);
data.letters.push(
`Objet — Freyming, mariage n° 50 du 22 août 1928

Madame, Monsieur,

Je recherche la copie intégrale du mariage de mes arrière-grands-parents Émile Pierre Leydinger et Rose Walter, célébré à Freyming le 22 août 1928. Les deux entrées de la table des mariages renvoient à l’acte n° 50 (AD Moselle, 9 NUM /8E243, vues 295 et 308).

Je souhaite vérifier les dates et lieux de naissance des époux, leurs professions ainsi que les noms et prénoms de leurs parents. Pourriez-vous m’indiquer comment obtenir cet acte avec ses éventuelles mentions marginales ?

Merci de me prévenir avant toute reproduction payante.

Bien cordialement,
Nicolas Pieper
[Adresse postale]`,
`Objet — Fos-sur-Mer, décès n° 113 du 26 novembre 2019

Madame, Monsieur,

Je souhaiterais obtenir une copie intégrale de l’acte de décès de Patrick Jean Pierre Leydinger, né le 2 mai 1959 à Freyming-Merlebach et décédé le 26 novembre 2019 à Fos-sur-Mer, acte n° 113. Je cherche à vérifier les prénoms de ses parents.

Pourriez-vous m’indiquer la marche à suivre ?

Bien cordialement,
Nicolas Pieper
[Adresse postale]`,
`Objet — Mariage de Lucien Leydinger et Liliane Crouvoisier à [commune] le [date]

Madame, Monsieur,

Je recherche la copie intégrale de l’acte de mariage de mes grands-parents Lucien Armand Leydinger, né le 30 août 1936 à Merlebach, et Liliane Marguerite Crouvoisier. Je souhaite notamment connaître les noms et prénoms des parents de la mariée ainsi que son lieu de naissance.

Pourriez-vous m’indiquer les justificatifs de filiation à fournir et le mode de transmission à privilégier ?

Bien cordialement,
Nicolas Pieper
[Adresse postale]`);
data.letters.push(`Objet — Juvelize, familles Crouvoisier et Robert de 1905 à 1917

Madame, Monsieur,

Je cherche à vérifier si les enfants suivants de Juvelize ont pour parents Jean-Baptiste Crouvoisier et Marie Félicie Robert, mariés dans la commune le 21 janvier 1896.

• Eugen Hubert Crouvoisier, naissance n° 7 du 14 juin 1905
• Eugen Crouvoisier, naissance n° 7 du 17 octobre 1911
• Adèle Crouvoisier, naissance n° 1 du 23 février 1917

Je recherche aussi les décès d’Alfons Robert, n° 2 du 22 mars 1911, et de Marie Sophie Guépratte, également inscrite à Robert, n° 4 du 20 avril 1917. Je souhaiterais vérifier si les actes les donnent pour époux et précisent les dates de décès.

Les tables des Archives de la Moselle renvoient à la cote 9 NUM /8E358, vues 53, 57 et 60. Pourriez-vous m’indiquer comment consulter ces actes ou en obtenir une copie et me prévenir avant tout frais ?

Bien cordialement,
Nicolas Pieper
[Adresse postale]`);
data.letters.push(`Objet — Mosellans évacués de Merlebach, 1939–1940

Madame, Monsieur,

Je recherche deux foyers de Merlebach dans les listes d’évacués de 1939. Leur commune d’accueil reste inconnue. Les cotes 4 M 1206, 4 M 1209 et 4 M 676 pourraient compléter les index des dossiers de la série 22 W.

• Marguerite Yvette Breyer, également prénommée Ivette, née à Merlebach le 30 janvier 1928, fille de Guillaume Breyer et de Marie Kupper.
• Émile Pierre Leydinger et Rose Walter, mariés à Freyming le 22 août 1928, et leur fils Lucien, né à Merlebach le 30 août 1936.

L’index de 1939–1940 mentionne deux fois Nicolas Kupper, à Civray (22 W 33) et à Saint-Romain (22 W 116). L’un de ces dossiers concerne-t-il Nicolas Kupper né à Merlebach le 15 novembre 1871, époux d’Anne Catherine Pfeiffer ? Sa fille Marie ou sa petite-fille Yvette y figurent-elles ?

Pour les Leydinger, deux entrées sous Leidinger apparaissent à Thollet (22 W 121, Jean) et à Pressac (22 W 91, Sophie). Dans cette dernière commune figure aussi Mathilde Breyer. Pourriez-vous m’indiquer comment consulter la composition des foyers et retrouver les lieux d’accueil de ces deux familles ?

Merci de m’indiquer les frais éventuels avant toute reproduction.

Bien cordialement,
Nicolas Pieper`,`Objet — Acte de décès n° 86 de 2015 à Forbach

Madame, Monsieur,

Je souhaiterais obtenir la copie intégrale de l’acte de décès d’Irène Leydinger, épouse Hewener, née à Merlebach le 1ᵉʳ juin 1926 et décédée à Forbach le 16 février 2015, acte n° 86. Je cherche à vérifier sa parenté avec mon grand-père Lucien Leydinger.

Merci de m’indiquer les modalités de délivrance.

Bien cordialement,
Nicolas Pieper
[Adresse postale]`);
data.letters.push(`Betreff — Geburt von Wilhelm Breyer am 22. August 1897 in Hamborn

Sehr geehrte Damen und Herren,

für meine Familienforschung suche ich den Geburtseintrag von Wilhelm Breyer, in Frankreich Guillaume Breyer genannt. Laut den französischen Archives nationales wurde er am 22. August 1897 in Hamborn geboren. 1920 heiratete er in Merlebach in Lothringen Marie Kupper. 1927 war er dort als Bergmann wohnhaft.

Der Taufeintrag Nr. 544 vom 9. September 1897 in St. Johann, Hamborn, nennt Christian Breyer und Josephine Sabine Trunzler als Eltern. Die Familie wohnte in Fahrn.

Könnten Sie bitte im Geburtsregister des Standesamtes Hamborn (Bestand 315) nachsehen und mir mitteilen, ob auch Belegakten (Bestand 316) erhalten sind? Ich suche insbesondere die vollständigen Namen seiner Eltern, ihren Beruf, ihren Wohnort und etwaige Randvermerke.

Bitte teilen Sie mir vorab die Kosten für die Recherche und eine digitale Kopie mit.

Mit freundlichen Grüßen
Nicolas Pieper`,`Objet — Dossier Breyer et Kupper, BB/11/9444, n° 15270 X 26

Madame, Monsieur,

Je cherche à consulter le dossier 15270 X 26 sous la cote BB/11/9444 à Pierrefitte-sur-Seine. Les deux décrets du 5 janvier 1927 (BB/34/458, documents 11 et 8) renvoient à cette même référence.

Il s’agit de Guillaume Breyer, mineur né à Hamborn le 22 août 1897, et de Marie Breyer née Kupper à Merlebach le 14 mai 1899. L’inventaire cite aussi Juliette Breyer, née le 9 novembre 1924.

Le dossier contient-il des extraits d’état civil, un état des enfants, les noms des parents de Guillaume ou une photographie ? Pourriez-vous m’indiquer les modalités de consultation et, le cas échéant, les frais de reproduction avant toute commande ?

Bien cordialement,
Nicolas Pieper`);
data.letters.push(
`Objet — Pierre Jean Leydinger, naissance et mariage à Freyming

Madame, Monsieur,

Je cherche à vérifier une filiation dans ma famille. Pourriez-vous me transmettre une copie ou un relevé de la naissance de Pierre Jean Leydinger, inscrite à Freyming le 1er novembre 1928, acte n° 248 ?

Un mariage entre Pierre Jean Leydinger et Marie Rose Moser figure également à Freyming le 4 novembre 1949, acte n° 104. Les prénoms et noms des parents du marié ainsi que sa date de naissance me permettraient de vérifier s’il s’agit de la même personne.

Merci de bien vouloir me prévenir avant tout frais.

Bien cordialement,
Nicolas Pieper`,
`Objet — Décès de Gilbert Charles Émile Leydinger à Creutzwald, acte n° 18 de 1935

Madame, Monsieur,

Pourriez-vous m’adresser la copie de l’acte de décès n° 18 de Gilbert Charles Émile Leydinger, inscrit à Creutzwald le 23 mars 1935 ? Je cherche à distinguer deux homonymes. À défaut de copie, l’âge, le lieu de naissance, les noms et prénoms des parents et, le cas échéant, du conjoint me seraient particulièrement utiles.

Merci de me prévenir avant tout frais.

Bien cordialement,
Nicolas Pieper`,
`Objet — Mariage de Sophie Walter et de Louis Rinner à Merlebach, n° 33 de 1932

Madame, Monsieur,

Dans le cadre d’une recherche sur ma famille, pourriez-vous m’adresser une copie de l’acte de mariage n° 33 du 2 juillet 1932 à Merlebach entre Sophie Walter et Louis Rinner ?

À défaut, je vous serais reconnaissant de m’indiquer les date et lieu de naissance de Sophie, ainsi que les noms, prénoms et domiciles de ses parents. Ces indications me permettraient de comparer sa filiation avec celle de Rose Walter, mariée en 1928 à Freyming.

Merci de me prévenir avant tout frais.

Bien cordialement,
Nicolas Pieper`,
`Objet — Décès d’Anne Rose Pister née Leydinger à Forbach, n° 101 de 2025

Madame, Monsieur,

Pourriez-vous me faire parvenir la copie de l’acte de décès n° 101 de l’année 2025, concernant Anne Rose Leydinger, épouse Pister, née le 15 avril 1933 à Merlebach et décédée le 16 février 2025 à Forbach ?

J’aimerais vérifier les noms et prénoms de ses parents dans le cadre d’une recherche familiale. Merci de me prévenir avant tout frais.

Bien cordialement,
Nicolas Pieper`);
data.letters.push(
`Objet — Décès d’Alfred Georges Walter à Freyming-Merlebach en 2008

Madame, Monsieur,

Je recherche l’acte de décès n° 361 d’Alfred Georges Walter, né le 26 mai 1921 à Merlebach et mort le 7 décembre 2008 à Freyming-Merlebach. Pourriez-vous m’en adresser une copie ou m’indiquer les noms et prénoms de ses parents et de son éventuel conjoint ?

Merci de me prévenir avant tout frais.

Bien cordialement,
Nicolas Pieper`,
`Objet — Naissance de Sophie Walter à Merlebach, 19 avril 1913

Madame, Monsieur,

Je souhaite comparer les filiations de Sophie et de Rose Walter. Pourriez-vous me transmettre une copie de la naissance de Sophie Walter à Merlebach le 19 avril 1913 ? Je lis le n° 54 dans la table décennale, vue 219 de la cote 9 NUM /8E462.

À défaut, le nom de naissance de sa mère, les prénoms, âges, professions et lieux d’origine de ses parents ainsi que les éventuelles mentions marginales me seraient très utiles.

Merci de me prévenir avant tout frais.

Bien cordialement,
Nicolas Pieper`);
data.letters.push(`Objet — Freyming, mariage n° 29 du 15 juin 1936

Madame, Monsieur,

La table des mariages de Freyming indique Chrétien Breyer et Anne Marie Adt le 15 juin 1936, acte n° 29. Pourriez-vous me transmettre une copie de cet acte ou me préciser les prénoms, l’âge et le lieu de naissance de l’époux, les noms de ses parents et celui de son épouse ?

Je cherche à distinguer plusieurs homonymes. Toute mention d’une précédente union serait précieuse. Merci de me prévenir avant tout frais.

Bien cordialement,
Nicolas Pieper`);
data.letters.push(`Betreff — Geburtseintrag von Rose Walter, 1908, Großrosseln

Sehr geehrte Damen und Herren,

für meine Familienforschung suche ich den Geburtseintrag meiner Urgroßmutter Rose (Rosa, Rosalia) Walter. Sie wurde 1908 in Deutschland geboren und heiratete am 22. August 1928 in Freyming (Lothringen) Émile Pierre Leydinger. Der Vater hieß vermutlich Georg Walter, die Mutter Anna Wussler (auch Wüssler oder Wußler). Der Geburtsort von Rose ist nicht gesichert. Großrosseln kommt in Frage.

Könnten Sie bitte im Namensverzeichnis der Geburten von 1908 für Großrosseln nachsehen? Falls die Register bereits an ein Archiv abgegeben wurden, wäre ich Ihnen für dessen Anschrift dankbar.

Bitte teilen Sie mir vorab mit, ob Kosten entstehen.

Mit freundlichen Grüßen
Nicolas Pieper`);
data.letters.push(`Objet — Dossier du personnel de Guillaume Breyer, mineur à Merlebach en 1927

Madame, Monsieur,

Je recherche le dossier professionnel de Wilhelm dit Guillaume Breyer, né le 22 août 1897 à Hamborn en Allemagne. Son baptême à Saint-Jean de Hamborn nomme Christian Breyer et Josephine Sabine Trunzler. Il épouse Marie Kupper à Merlebach le 2 juin 1920. Les Archives nationales le disent mineur à Merlebach en janvier 1927, dossier de naturalisation 15270 X 26.

Conservez-vous une fiche à son nom dans les fonds des compagnies minières ou des Houillères du bassin de Lorraine ? Je cherche en priorité la composition du foyer après janvier 1928. Parmi les enfants, je voudrais vérifier les mentions de Juliette, née le 9 novembre 1924, et de Marguerite Yvette, également écrite Ivette, née le 30 janvier 1928.

Je m’intéresse aussi à ses postes, à ses logements et à l’existence éventuelle d’un portrait. Pourriez-vous m’indiquer les références, les modalités de consultation et les possibilités de reproduction pour la famille ?

Merci de me prévenir avant tout frais.

Bien cordialement,
Nicolas Pieper`);
data.letters.push(`Betreff — Geburten der Familie Walter in Berghaupten, 1905 und 1908

Sehr geehrte Damen und Herren,

für meine Familienforschung suche ich die Geburtseinträge von Luise (Louise) Walter, geboren 1905, und Rose (Rosa) Walter, geboren 1908. Als Eltern kommen Georg Walter und Anna Wußler (Wussler, Wüssler) in Frage. Die beiden Frauen heirateten 1928 in Lothringen, Louise am 14. Mai in Forbach und Rose am 22. August in Freyming.

Könnten Sie bitte prüfen, ob diese Geburten im Namensverzeichnis von Berghaupten verzeichnet sind? Falls möglich, interessieren mich die genauen Geburtsdaten, die Eintragsnummern sowie die Namen, Berufe und Herkunftsorte der Eltern. Gibt es einen Hinweis auf die Eheschließung der Eltern?

Sollte ein Archiv zuständig sein, wäre ich für einen Hinweis dankbar. Bitte informieren Sie mich vorab über etwaige Kosten und warten Sie meine Zustimmung ab.

Herzlichen Dank für Ihre Hilfe und freundliche Grüße
Nicolas Pieper`);
data.letters.push(`Objet — Metz, naissance d’Emma Louise Marie Walter du 24 septembre 1926

Madame, Monsieur,

Je souhaite consulter l’acte de naissance n° 1788 d’Emma Louise Marie Walter, née à Metz le 24 septembre 1926, y compris les mentions marginales. La table décennale 9 NUM /8E467/23 donne son nom à la vue 409 et un ajout sous Flaus à la vue 127.

Pourriez-vous m’indiquer où consulter ce registre ou comment obtenir une reproduction à distance de cet acte ? Merci de ne pas engager de frais sans mon accord.

Bien cordialement,
Nicolas Pieper`);
data.letters.push(`Objet — Fonds 1675 W, médaille de la Famille française à Freyming en 1949

Madame, Monsieur,

Le Journal officiel du 4 mai 1949, page 198 F. F., mentionne à Freyming Mme Leidinger, née Mohr, mère de sept enfants. Un premier décret du 6 février 1931 nomme déjà, dans la même commune et avec le même nombre d’enfants, Marguerite Mohr et son mari Jean Leidinger (Journal officiel des 9 et 10 février, page 1745). Le mariage du couple a eu lieu le 2 janvier 1904 à Sainte-Marie-aux-Chênes.

Le versement 1675 W du service de la médaille de la Famille française conserve-t-il son dossier ? S’il est communicable, serait-il possible d’obtenir la copie du feuillet énumérant les enfants ou de savoir si Émile Pierre Leydinger, époux de Rose Walter, y figure avec sa date et son lieu de naissance ?

Je recherche aussi la référence d’un éventuel fonds pour la médaille de Marguerite en 1931 et celle de Mme Leydinger, née Rose Walter, à Merlebach en 1938. Merci de m’indiquer les modalités de consultation et de ne pas engager de frais sans mon accord.

Bien cordialement,
Nicolas Pieper`);
data.letters.push(`Objet — Naissance de Christian Breyer à Vaudreching, le 14 avril 1905

Madame, Monsieur,

Dans le cadre de mes recherches familiales, je souhaiterais obtenir une copie, de préférence numérique, de l’acte de naissance de Christian Breyer, inscrit à Vaudreching (Wallerchen) le 14 avril 1905 sous le n° 5. La référence figure à droite, vue 81 de la table décennale conservée aux Archives de la Moselle sous la cote 9 NUM /8E703.

Si une copie n’est pas possible, pourriez-vous m’indiquer les noms, prénoms, professions et lieux de résidence des parents, ainsi que les éventuelles mentions marginales de mariage et de décès ? Je cherche à vérifier si les parents sont Christian Breyer et Joséphine Sabine Trunzler, et si ce fils est le Chrétien Breyer qui s’est marié à Freyming en 1927 puis en 1936.

Bien cordialement,
Nicolas Pieper`);
data.letters.push(`Betreff — Familienforschung – Heirat Mohr und Weis im Januar 1882

Sehr geehrte Damen und Herren,

mir liegt eine Kopie des Zweitregisters B, Nr. 4, zur Heirat von Jacob Mohr und Anna Weiß aus Schwarzenholz vor. Am Anfang lese ich den 18. Januar 1882. Die Beglaubigung am Ende der zweiten Seite scheint jedoch auf den 16. Januar datiert zu sein.

Könnten Sie bitte das Datum im Hauptregister prüfen? Jacob wurde am 3. Juni 1858 und Anna am 13. August 1859 in Schwarzenholz geboren. Als Mutter des Bräutigams wird die unverheiratete Elisabeth Mohr genannt. Der Geburtseintrag Nr. 52 von 1858 nennt ihr Alter mit 26 Jahren.

Bitte teilen Sie mir etwaige Kosten vorab mit. Bitte beginnen Sie keine kostenpflichtige Recherche oder Reproduktion ohne meine ausdrückliche Zustimmung.

Vielen Dank für Ihre Unterstützung.

Mit freundlichen Grüßen
Nicolas Pieper`);
data.letters.push(`Betreff — Historisches Geburtsregister Püttlingen – Margareta Mohr, September 1883

Sehr geehrte Damen und Herren,

ich suche im historischen Geburtsregister von Püttlingen nach Margareta Mohr, Tochter des Bergmanns Jakob Mohr und seiner Ehefrau Anna Weis (auch Weiss oder Weiß).

Ihre Heiratsurkunde vom 2. Januar 1904 in Sainte-Marie-aux-Chênes (Moselle), Nr. 1, nennt Püttlingen und den 29. September 1883. In einer Abschrift steht dagegen der 21. September. Könnten Sie mir bitte die Registernummer, den Geburtstag, die Namen und den damaligen Wohnort der Eltern sowie eventuelle Randvermerke mitteilen?

Falls ein alphabetisches Namensverzeichnis vorliegt, interessiert mich auch ein möglicher Eintrag für Emil Peter Leydinger oder Leidinger um 1907, einen Sohn von Johann Leydinger und Margareta geb. Mohr. Er heiratete am 22. August 1928 in Freyming. Für diese zweite Frage genügt mir ein Hinweis auf ein zugängliches Register.

Eine einfache Auskunft oder ein Verweis an das zuständige Archiv wäre sehr hilfreich. Ich bestelle keine beglaubigte Urkunde.

Bitte teilen Sie mir etwaige Kosten vorab mit. Bitte beginnen Sie keine kostenpflichtige Recherche oder Reproduktion ohne meine ausdrückliche Zustimmung.

Vielen Dank für Ihre Unterstützung.

Mit freundlichen Grüßen
Nicolas Pieper`);
data.letters.push(`Betreff — Ahnenforschung in Pflugscheid – Anna Weis und Jakob Mohr, 1933 und 1937

Sehr geehrte Damen und Herren,

für meine Familienforschung möchte ich zwei Sterbeeinträge aus Pflugscheid, damals Güchenbach, überprüfen. Die Heiratsurkunde ihrer Tochter Margareta Mohr vom 2. Januar 1904 in Sainte-Marie-aux-Chênes (Moselle) nennt die Eheleute Jakob Mohr und Anna Weis in Pflugscheid.

In einem Stammbaum finde ich folgende Angaben, die ich noch nicht durch die Originale belegen kann.

Anna Weis (auch Weiss oder Weiß), Ehefrau von Jakob Mohr, geboren am 13. August 1859 in Schwarzenholz, soll am 28. April 1933 in Pflugscheid verstorben sein.

Für Jakob Mohr, Bergmann, geboren am 3. Juni 1858 in Schwarzenholz, verweist der Randvermerk im Geburtseintrag auf den Sterbeeintrag Nr. 64/1937 vom 14. Oktober 1937.

Könnten Sie mir bitte die Registernummern sowie die Angaben zu Geburtsorten, Eltern, Ehepartner und anzeigender Person nennen, soweit sie aus den Einträgen hervorgehen? Falls erhalten, würde mir auch ein Hinweis auf eine historische Familienmeldekarte mit Kindern und Zu- oder Wegzügen helfen. Eine einfache Auskunft oder ein Verweis an das zuständige Archiv genügt mir.

Bitte teilen Sie mir etwaige Kosten vorab mit. Bitte beginnen Sie keine kostenpflichtige Recherche oder Reproduktion ohne meine ausdrückliche Zustimmung.

Vielen Dank für Ihre Unterstützung.

Mit freundlichen Grüßen
Nicolas Pieper`);
data.letters.push(`Betreff — Familienforschung in Holz – Christian Breyer 1858 und Heirat Breyer–Langenfeld 1852

Sehr geehrte Damen und Herren,

ich möchte eine Familienlinie aus Holz bei Heusweiler überprüfen. Im Taufeintrag seines Sohnes Wilhelm vom 9. September 1897 in Hamborn-St. Johann, Nr. 544, wird der Bergmann Christian Breyer als aus Holz bei Saarbrücken stammend bezeichnet.

Als mögliche Geburt von Christian Breyer ist der 31. Oktober 1858 in Holz überliefert. Die Eltern sollen der Bergmann Johann Nikolaus Breyer aus Sulzbach und Maria Langenfeld aus Limbach gewesen sein. Als Heirat der beiden ist der 25. August 1852 in Heusweiler angegeben.

Könnten Sie mir bitte mitteilen, ob die Register bei Ihnen oder in einem anderen Archiv liegen und ob es frei zugängliche Digitalisate oder Namensverzeichnisse gibt? Falls eine kurze kostenfreie Auskunft möglich ist, interessieren mich besonders die Registernummern und die Eltern des Kindes sowie der beiden Brautleute. Ich bestelle keine Urkunden.

Bitte teilen Sie mir etwaige Kosten vorab mit. Bitte beginnen Sie keine kostenpflichtige Recherche oder Reproduktion ohne meine ausdrückliche Zustimmung.

Vielen Dank für Ihre Unterstützung.

Mit freundlichen Grüßen
Nicolas Pieper`);
data.letters.push(`Betreff — Familienforschung in Wadgassen – Breyer, Trunzler und Forster (1862, 1867, 1885)

Sehr geehrte Damen und Herren,

im Taufbuch von Hamborn-St. Johann vom 9. September 1897, Nr. 544, wird Josephine Sabine Trunzler aus Wadgassen als Mutter von Wilhelm Breyer genannt. Um die Angaben in den Familienbüchern zu prüfen, suche ich die folgenden Einträge in den historischen Registern von Wadgassen.

Am 28. Oktober 1885 sollen der Bergmann Christian Breyer aus Holz und Josephine Sabine Trunzler (auch Truntzler) geheiratet haben. Josephine soll am 28. August 1867 in Wadgassen als Tochter von Paul Trunzler und Margaretha Karolina Forster geboren worden sein.

Für die Heirat von Paul und Margaretha ist der 13. März 1862 überliefert. Gerade bei diesem Eintrag interessieren mich der Geburtstag der Braut in Völklingen und der Vorname ihres Vaters. Die Familienbücher und Stammbäume nennen zwei verschiedene Männer, Johann Sebastian und Johann Peter Forster.

Könnten Sie mir bitte das zuständige Archiv und gegebenenfalls einen Zugang zu Digitalisaten oder Registern nennen? Falls eine kurze kostenlose Auskunft möglich ist, würden mir die Nummern der Einträge und die genannten Eltern sehr helfen. Ich bestelle keine beglaubigten Urkunden.

Bitte teilen Sie mir etwaige Kosten vorab mit. Bitte beginnen Sie keine kostenpflichtige Recherche oder Reproduktion ohne meine ausdrückliche Zustimmung.

Vielen Dank für Ihre Unterstützung.

Mit freundlichen Grüßen
Nicolas Pieper`);
data.letters.push(`Objet — Décès de Juliette Breyer à Creutzwald, acte n° 90 de 2008

Madame, Monsieur,

Je recherche le décès de Juliette Breyer, survenu à Creutzwald le 3 juillet 2008, acte n° 90. Elle était née le 9 novembre 1924 à Merlebach.

Une copie numérique ou simplement le relevé des noms et prénoms de ses parents et de son conjoint, si ces indications figurent dans l’acte, me permettrait de vérifier une filiation. Merci de ne pas engager de frais sans mon accord.

Je vous remercie de votre aide.

Bien cordialement,
Nicolas Pieper`);
data.letters.push(`Objet — Saint-Avold, décès des familles Mundanjohl et Muller

Madame, Monsieur,

Je cherche à vérifier les filiations de la famille Kupper de Merlebach. Pourriez-vous m’adresser par courriel une copie des actes de décès suivants, enregistrés à Saint-Avold, ou m’indiquer les dates de naissance et les noms et prénoms des parents ?

• Guillaume Auguste Mundanjohl, le 13 septembre 1982, acte n° 216.
• Marguerite Julie Mundanjohl, le 23 juillet 1992, acte n° 252.
• Ambroise Muller, le 24 octobre 2001, acte n° 347.

Merci de ne pas engager de frais sans mon accord et de m’indiquer si une autre démarche est nécessaire.

Bien cordialement,
Nicolas Pieper`,`Objet — Thannenkirch, naissance de Jean Joseph Fluck le 24 juin 1906

Madame, Monsieur,

Je cherche à identifier Jean Joseph Fluck, époux de Marguerite Muller à Merlebach le 26 novembre 1937, acte n° 55. La date de naissance varie selon les relevés.

Pourriez-vous m’adresser une copie de la naissance de Jean Joseph ou Johann Joseph Fluck à Thannenkirch le 24 juin 1906, avec sa marge, ou me dire si ce mariage y figure et quels sont les noms de ses parents ?

Merci de me prévenir avant toute reproduction payante.

Bien cordialement,
Nicolas Pieper`);
data.letters.push(`Objet — Carling, décès de Marie-Rose Moser le 2 avril 2008

Madame, Monsieur,

Je cherche à identifier Marie Rose Moser, qui a épousé Pierre Jean Leydinger à Freyming le 4 novembre 1949.

Pourriez-vous m’adresser la copie de l’acte de décès n° 11 du 2 avril 2008 à Carling, au nom de Marie-Rose Moser, née le 1ᵉʳ avril 1928 à Freyming, ou me dire si cet acte nomme Pierre Jean Leydinger comme époux ?

Merci de me prévenir avant toute reproduction payante.

Bien cordialement,
Nicolas Pieper`,`Betreff – Peter Heck und Agnes Brill in Bettingen und Limbach

Sehr geehrte Damen und Herren,

Peter Heck aus Bettingen, geboren 1753, heiratete am 25. April 1786 in Limbach Agnes Brill. Sie war zuvor mit Johann Klinkner verheiratet.

Könnten Sie mir anhand der Schmelzer Einwohnerbücher oder des Traueintrags die Eltern dieses Peter Heck und möglichst sein Taufdatum nennen? Mich interessiert auch, ob Eva Heck, geboren 1791 in Limbach und 1816 mit Peter Langenfeld verheiratet, als Tochter dieses Paares verzeichnet ist.

Schon eine kurze Auskunft mit der Familiennummer oder einer Seitenangabe wäre mir eine große Hilfe. Bitte beginnen Sie keine kostenpflichtige Recherche ohne meine Zustimmung.

Vielen Dank und freundliche Grüße
Nicolas Pieper`);
data.letters.push(...[
  "Objet — Rombas – naissance n° 113 de Peter Leidinger, le 30 juillet 1909\n\nMadame, Monsieur,\n\nJe cherche à distinguer deux familles Leidinger et Leydinger établies dans le bassin de l’Orne au début du XXᵉ siècle.\n\nPourriez-vous m’adresser par courriel une copie de l’acte de naissance n° 113 de Peter Leidinger, né le 30 juillet 1909 à Rombas (Rombach), avec les éventuelles mentions en marge ? La table décennale le situe en haut de la vue 350 de la cote 8E594.\n\nÀ défaut de copie, ses prénoms complets, les noms de ses parents et l’éventuelle mention d’un mariage à Freyming le 22 août 1928 me permettraient de vérifier cette piste. Merci beaucoup pour votre aide.\n\nMerci de me prévenir avant toute reproduction payante.\n\nBien cordialement,\nNicolas Pieper",
  "Objet — Dieuze – naissances Crouvoisier de 1931, 1933 et 1941\n\nMadame, Monsieur,\n\nJe cherche à vérifier si trois enfants nés à Dieuze avaient les mêmes parents, Joseph Jean Baptiste Crouvoisier et Élise Hubsch. Les tables décennales de la commune donnent les repères suivants.\n\n• Marie-Thérèse Élisabeth Crouvoisier, le 5 mars 1931\n• François Laurent Crouvoisier, acte du 17 novembre 1933\n• Roland Alfred Crouvoisier, le 12 juillet 1941, avec une correction manuscrite dans la table\n\nPourriez-vous m’adresser par courriel une copie des actes ou, à défaut, un relevé des dates de naissance, des noms et prénoms des parents ainsi que de leurs professions, si elles sont indiquées ?\n\nLa priorité est l’acte de François Laurent. Une mention marginale de décès permettrait peut-être de le rapprocher d’un enfant décédé en décembre 1944.\n\nMerci de me prévenir avant toute reproduction payante.\n\nBien cordialement,\nNicolas Pieper",
  "Objet — Bouzonville – François Crouvoisier, décès du 19 décembre 1944, référence 12/1953\n\nMadame, Monsieur,\n\nDans la table décennale des décès de Bouzonville (Archives départementales de la Moselle, 9 NUM / 8E109), j’ai relevé la ligne de François Crouvoisier au 19 décembre 1944, avec la référence « n° 12/1953 ». La table de Freistroff renvoie à Bouzonville pour les années de rattachement.\n\nPourriez-vous m’adresser par courriel la copie de cette inscription au registre des décès, ou m’en indiquer les prénoms, les date et lieu de naissance, le lieu du décès et la filiation ? Si le texte renvoie à un jugement, sa date et le nom du tribunal me seraient également utiles.\n\nJe cherche à vérifier s’il s’agit de François Laurent Crouvoisier, dont la naissance a été enregistrée à Dieuze en novembre 1933.\n\nMerci de me prévenir avant toute reproduction payante.\n\nBien cordialement,\nNicolas Pieper",
  "Objet — Seltz – naissance de Roger Joseph Crouvoisier, acte n° 21 de 1924\n\nMadame, Monsieur,\n\nJe recherche l’acte de naissance de Roger Joseph Crouvoisier, né à Seltz le 19 août 1924. La table décennale des naissances de Seltz, conservée aux Archives d’Alsace sous la cote 4 E 900 /69, le mentionne sous le n° 21.\n\nPourriez-vous m’en adresser une copie par courriel ou, à défaut, m’indiquer les noms, prénoms et professions de ses parents ainsi que leur commune de domicile à la naissance ?\n\nCette indication me permettrait de vérifier une filiation proposée dans plusieurs arbres de famille.\n\nMerci de me prévenir avant toute reproduction payante.\n\nBien cordialement,\nNicolas Pieper",
  "Objet — Dauendorf – acte de décès n° 29 du 10 octobre 2010, Odette Crouvoisier\n\nMadame, Monsieur,\n\nJe cherche à vérifier la filiation d’Odette Marie Crouvoisier, née à Metz le 10 novembre 1931 et décédée à Dauendorf le 10 octobre 2010, acte n° 29. Son dernier prénom apparaît sous les formes « Zusane » dans le fichier des décès et « Suzanne » dans la table des naissances de Metz.\n\nAuriez-vous la possibilité de me transmettre par courriel une copie de cet acte de décès ou, à défaut, un relevé de ses prénoms et des noms et prénoms de ses parents ?\n\nJ’ai retrouvé le nom de son père dans le journal de Metz de novembre 1931. Le nom de sa mère me permettrait de distinguer deux familles Crouvoisier de la même génération.\n\nMerci de me prévenir avant toute reproduction payante.\n\nBien cordialement,\nNicolas Pieper",
  "Objet — François Laurent Crouvoisier, victime civile, AC 21 P 329660\n\nMadame, Monsieur,\n\nJe recherche des informations sur François Laurent Crouvoisier, né le 17 novembre 1933 à Dieuze (Moselle) et décédé le 19 décembre 1944. Le lieu de décès est indexé « Froistroff » dans Mémoire des Hommes, fiche 2542286. La table de Freistroff renvoie à Bouzonville, où une inscription au même nom porte la référence 12/1953.\n\nDans le dossier AC 21 P 329660, existerait-il une pièce permettant de connaître les noms et prénoms des parents, le lieu exact et les circonstances du décès ? Je serais reconnaissant de pouvoir en recevoir une reproduction numérique si cette pièce est communicable, ou d’en connaître les modalités de consultation.\n\nMerci de me prévenir avant toute reproduction payante.\n\nBien cordialement,\nNicolas Pieper"
]);
data.letters.push(`Objet — Saint-Avold, mariage de Pierre Muller et Catherine Mathieu en 1815

Madame, Monsieur,

Je cherche à vérifier la filiation de Pierre Muller, cloutier. Son mariage avec Catherine Mathieu est signalé à Saint-Avold le 29 avril 1815, son décès dans la même commune le 31 juillet 1860.

Pourriez-vous m’indiquer les noms et prénoms de ses parents dans ces deux actes, en particulier le nom de naissance de sa mère ? L’acte de mariage précise-t-il la date et le lieu de naissance du marié ou les pièces qu’il a présentées ? Je souhaite comparer ces indications avec le registre du 22ᵉ de ligne, qui mentionne un cloutier né à Morsbach le 11 mai 1789.

Si les copies ne sont pas disponibles à distance, je serais reconnaissant de connaître les numéros des actes et les références des microfiches à consulter. Merci de me prévenir avant toute reproduction payante.

Bien cordialement,
Nicolas Pieper`);
data.letters.push(`Betreff — Familienforschung – Nikolaus Breyer aus Sulzbach, Geburt 1821 und Tod 1865

Sehr geehrte Damen und Herren,

für meine Familienforschung suche ich zwei Einträge zu dem Bergmann Johann Nikolaus Breyer aus Sulzbach. Er soll dort am 1. September 1821 geboren und am 1. März 1865 gestorben sein. 1852 heiratete er Maria Langenfeld aus Limbach.

Nach Ihrer Übersicht der Standesamtsbezirke wurden die Einträge für Sulzbach von 1799 bis 1865 in Dudweiler geführt. Liegen diese Register bei Ihnen? Mich interessieren vor allem die Namen, der Beruf und der Wohnort der Eltern im Geburtseintrag sowie die Angaben zu Eltern und Ehefrau im Sterbeeintrag.

Gibt es für diese Jahre alphabetische Verzeichnisse oder frei zugängliche Digitalisate, in denen ich selbst suchen kann?

Bitte teilen Sie mir etwaige Kosten vorab mit. Bitte beginnen Sie keine kostenpflichtige Recherche ohne meine ausdrückliche Zustimmung.

Vielen Dank für Ihre Unterstützung.

Mit freundlichen Grüßen
Nicolas Pieper`,`Betreff — Heirat Müller und Egless 1821 und Einwohnerliste vom 3. Dezember 1846

Sehr geehrte Damen und Herren,

für meine Familienforschung suche ich die Heiratsurkunde von Claude Alexandre (Claudius) Müller und Marie Catherine Egless, vermutlich 1821 in Saarlouis. Der Bräutigam soll am 24. April 1777 in Saarlouis geboren und Hufschmied gewesen sein. Wichtig sind für mich die Namen der Eltern beider Brautleute. Ihre Tochter Anna Maria, geboren um 1825, heiratete am 8. Januar 1852 Wilhelm (Guillaume) Pieper.

Außerdem habe ich in der Deutschen Digitalen Bibliothek die Listen der sämtlichen Civil-Einwohner zu Saarlouis vom 3. Dezember 1846 gefunden, Signatur B 03. 04.3. Könnten Sie bitte nachsehen, ob die Haushalte von Joachim Pieper und Suzanne Michel sowie der Familie Müller und Egless darin stehen? Alter, Beruf, Religion und Hausnummer würden mir sehr helfen.

Falls eine Suche nicht möglich ist, kann ich die Listen auch vor Ort oder als Digitalisat durchsehen.

Bitte teilen Sie mir etwaige Kosten vorab mit und warten Sie meine Zustimmung ab.

Vielen Dank für Ihre Unterstützung.

Mit freundlichen Grüßen
Nicolas Pieper`);
data.letters.push(`Objet — Siersthal, mariage Rimlinger et Wurtz, février 1735

Madame, Monsieur,

Je cherche à consulter l’acte de mariage de Vincent Rimlinger et Anne Élisabeth Wurtz, que des relevés situent à Siersthal le 15 février 1735. Le catalogue du Cercle généalogique de Metz mentionne le microfilm 626 071 pour les registres paroissiaux de Siersthal de 1682 à 1785.

Pourriez-vous m’indiquer la cote et la vue de cet acte, ou les conditions pour en obtenir une reproduction complète avec les signatures et les mentions en marge ?

Je souhaite vérifier le lieu d’origine et les parents de l’époux, ainsi que l’identité des témoins. Un Vincentius, fils de Nicolas Rimelin et de Maria Meyer, a été baptisé le 17 août 1702 à Heimsbrunn. Je cherche à savoir s’il s’agit du même homme.

Merci de me prévenir avant toute reproduction payante.

Bien cordialement,
Nicolas Pieper`);
// Conserver les numéros des anciens renvois pour les favoris.
const received=new Map([
 [3,'PSG1'],[0,'CIV28Y'],[17,'CIV28I'],[21,'CIV28G'],[23,'CIV28A'],[38,'CIV28J'],[41,'CIV28M'],[43,'CIV28P'],[44,'DIE31'],[13,'FOS2']
]);
const openRequests=requests.filter(([i])=>!received.has(i));
function letter(i){if(received.has(i))return modal(i===13?'Fos-sur-Mer, décès n° 113 de 2019':i===3?'Mariage retrouvé à Sarreguemines, n° 16':'Réponse reçue le 28 décembre 2026',i===3?ref('PSG1')+ref('PSG2'):ref(received.get(i)));let [,where,t,why,contact,url]=requests.find(r=>r[0]===i);modal(t,`<div class="eyebrow">${where}</div><p class="mt">${glue(why)}</p><p class="mt"><b>${contact}</b> · <a href="${url}" target="_blank" rel="noreferrer">Service ${ic('external')}</a></p><textarea id="model" rows="15" class="mt" aria-label="Demande modifiable">${e(data.letters[i]).replace(/\u00a0/g,' ')}</textarea><div class="row"><button class="btn" data-act="copy">Copier le texte</button><small>À compléter · aucun envoi automatique</small></div>`)}
// Une ligne par filiation contestée dans le GEDCOM. La dernière personne du
// chemin reste accessible quand on retire ses parents, on ne la compte donc pas.
const upstreamPaths=Object.values(paths).map(routes=>routes.map(path=>path.slice(0,-1)));
function dependsOn(ids){
 return upstreamPaths.filter(routes=>routes.every(path=>path.some(id=>ids.includes(id)))).length;
}
const researchTargets={
 7:['Les actes de Joseph et d’Élise établissent leur mariage. Pour connaître les parents de Liliane, vérifier sa filiation dans son acte de naissance ou son mariage avec Lucien.',14],
 12:['Lire à Freyming le mariage n° 50 du 22 août 1928. Les deux entrées de la table renvoient au même acte. Comparer les noms des parents d’Émile et de Rose avec les deux couples proposés.',12],
 13:['Relever le lieu de naissance de Rose et ses deux parents au mariage de Freyming, n° 50 du 22 août 1928. Les homonymes de Berghaupten restent à départager.',12],
 21:['Chercher la naissance du 28 août 1867 à Wadgassen sous Trunzler et Truntzler. Le baptême de son fils indique le village. Il reste à identifier les parents de Joséphine.',37],
 56:['Comparer la naissance du 20 mai 1830 à Donnelay au mariage des parents proposé le 11 novembre 1834. Chercher une reconnaissance et distinguer le François donné comme né en 1833.'],
 43:['Au mariage du 13 mars 1862 à Wadgassen, vérifier le prénom du père et le mois de naissance de la mariée. Les relevés hésitent entre deux frères et entre février et avril 1839.',37],
 86:['Comparer la naissance de Johann Sebastian à Völklingen en octobre 1798 avec son mariage de février 1827. Son frère Johann Peter se marie la même année.'],
 42:['Relever les parents de Paul à sa naissance à Wadgassen le 26 octobre 1836, puis comparer avec son mariage du 13 mars 1862.',37],
 77:['Chercher le baptême ou la naissance à Hestroff autour du 15 janvier 1802, puis le mariage avec Jean Dor le 16 mai 1820. Vérifier les graphies Kiefer et Kieffer.'],
 84:['Lire à Berus la naissance proposée le 14 mai 1808. Vérifier le métier du père et comparer les parents avec ceux du marié de Wadgassen en décembre 1833.'],
 103:['Relever la filiation au baptême du 8 mars 1823 ou aux jours suivants à Schwarzenholz. Comparer les parents au mariage du 1er juin 1819 et écarter l’homonyme née en 1810.'],
 206:['Comparer la naissance du 1er février 1796 à Saarwellingen au mariage du 1er juin 1819 à Schwarzenholz. Vérifier les prénoms Peter ou Andreas Peter et le métier du père.'],
 155:['À Hestroff, lire le mariage du 2 février 1796 avec Jean Kieffer et le rapprocher du baptême de juillet 1768. Chercher Marie et Anne Marie.'],
 32:['Chercher un extrait de baptême parmi les annexes du mariage à Sarrelouis le 19 juillet 1820. Comparer les mentions de janvier et de juin 1793.',11],
 72:['Vérifier au mariage de Saint-Avold le 29 avril 1815 si les parents sont ceux du cloutier du matricule 5 116.',49],
 1498:['Vérifier le mariage du 19 août 1686 à Weyer et chercher le baptême de Jean Michel Briedt dans les années voisines. Sa naissance vers 1685 est une estimation.'],
 2964:['À Soucht et à Siewiller, comparer le décès de Jean du 14 novembre 1729 avec les actes de mariage et de baptême. Sa naissance vers 1654 et le mariage de ses parents vers 1664 sont deux estimations.'],
 7207:['Relire la sépulture attribuée à Catherine le 6 décembre 1683 à Château-Salins. Chercher son âge et des parents cités. Le même arbre donne sa naissance vers 1603 et le mariage de ses parents en 1605.'],
 716:['Lire le mariage attribué au 15 février 1735 à Siersthal. Les baptêmes de Heimsbrunn identifient un foyer, mais le nom du marié ne suffit pas pour y rattacher Vincent.',52],
 394:['Rechercher le baptême de Christophe à Farschviller autour du 29 octobre 1776, puis le mariage du 20 février 1770. Le père proposé porte le même prénom.']
};
let priorityRows;
function priorities(){
 if(priorityRows)return priorityRows;
 const counts=new Map();
 for(const routes of upstreamPaths){
   const links=new Set(routes.flat());
   for(const id of links){
     if(!disputed.has(id))continue;
     if(!counts.has(id))counts.set(id,{id,total:0,exclusive:0});
     const row=counts.get(id);
     row.total++;
     if(routes.every(path=>path.includes(id)))row.exclusive++;
   }
 }
 priorityRows=[...counts.values()].sort((a,b)=>b.exclusive-a.exclusive||a.id-b.id);
 return priorityRows;
}
function reviewResults(query='',side=0){
 const term=fold(query.trim());
 const rows=priorities().filter(({id})=>{
   if(side&&!paths[id].some(path=>path[2]===side))return false;
   if(!term)return true;
   if(/^\d+$/.test(term))return personBySosa.get(term)===id;
   const p=P[id];
   return [id,p.father,p.mother].filter(Boolean).some(i=>fold([nameOf(P[i]),P[i].bp,P[i].dp].join(' ')).includes(term));
 });
 const entry=({id,total,exclusive})=>{
   const p=P[id],parents=[p.father,p.mother].filter(Boolean);
   const [target,request]=researchTargets[id]||[];
   const also=total-exclusive;
   return `<details class="proof">
    <summary><span class="weight">${exclusive}<small>${exclusive===1?'fiche':'fiches'}</small></span>
    <span><strong>${e(nameOf(p))}</strong><small>${e(parents.map(i=>nameOf(P[i])).join(' et '))}</small></span>${ic('down')}</summary>
    <div class="proof-body"><small>Sosa ${sosaNumbers(id)}${also?' · '+also+(also===1?' autre fiche reste accessible':' autres fiches restent accessibles')+' par un autre chemin.':''}</small>
    ${target?'<p><b>Acte à chercher</b> · '+e(target)+'</p>':p.note?'<p>'+e(p.note)+'</p>':''}
    <div class="row"><button class="under" data-id="${id}">Voir la fiche ${ic('arrow')}</button>
    <button class="under" data-source="${id}">Sources (${p.sources.length})</button>
    ${request?`<button class="under" data-letter="${request}">Modèle de demande ${ic('file')}</button>`:''}</div></div></details>`;
 };
 return `<p class="sm" role="status">${rows.length===0?'Aucune filiation trouvée. Essayez un autre nom ou une autre branche.':rows.length===1?'1 filiation à vérifier':rows.length+' filiations à vérifier'}</p>
   ${rows.slice(0,8).map(entry).join('')}${rows.length>8?`<details class="more-proofs"><summary>Afficher les autres filiations (${rows.length-8})</summary>${rows.slice(8).map(entry).join('')}</details>`:''}`;
}
function reviewPage(){
 return `<section class="review sheet pad mt"><div class="review-intro">
   <div><h2>Les filiations à vérifier</h2><p>Chaque ligne donne le nombre de fiches qui dépendent du lien avec les parents proposés. Ouvrez-la pour consulter les indices et les sources.</p>
   <details><summary>Comment lire les chiffres ?</summary><p>On écarte une filiation à la fois, en partant de la fratrie. Un ancêtre accessible par un autre chemin reste dans l’arbre. Le filtre choisit les lignes à voir, le calcul porte toujours sur tout l’arbre. Les nombres ne s’additionnent pas.</p><p>La liste reprend les liens signalés « à confirmer » dans le GEDCOM. Une référence peut être un simple relevé. L’absence d’une fiche dans cette liste ne garantit donc pas sa filiation.</p></details></div>
   <aside><div class="eyebrow">Freyming · 22 août 1928</div><h3>Un acte pour deux lignées</h3>
   <p>Le mariage n° 50 pourrait nommer les parents d’Émile et ceux de Rose. Ensemble, ces liens concernent ${dependsOn([12,13])} fiches.</p>
   <button class="under" data-letter="12">Préparer la demande ${ic('arrow')}</button></aside></div>
   <div class="review-tools"><label class="find">${ic('search')}<input type="search" id="proof-query" aria-label="Nom, lieu ou numéro Sosa" placeholder="Nom, lieu ou numéro Sosa"></label>
   <label class="sel"><select id="proof-side" aria-label="Branche"><option value="0">Toutes les branches</option>${[4,5,6,7].map(i=>`<option value="${i}">${e(short(P[i]))}</option>`).join('')}</select><i>${ic('down')}</i></label></div>
   <div id="proof-results">${reviewResults()}</div></section>`;
}

// Every word typed must appear in the title or the code of a source.
let sourceIndex;
function sourcesWith(query){
 const terms=fold(query.trim()).split(/\s+/).filter(Boolean);
 sourceIndex??=Object.keys(S).map(k=>[k,fold(k+' '+S[k].title)]);
 return sourceIndex.filter(([,text])=>terms.every(t=>text.includes(t))).map(([k])=>k);
}
function sourceResults(query=''){
 const found=sourcesWith(query);
 return `<p class="hint mt" role="status">${found.length?thousands(found.length)+(found.length===1?' référence':' références'):'Aucune référence trouvée. Essayez un mot plus court ou une autre orthographe.'}</p>${longList('sources',found,ref)}`;
}
function archives(){return segments('archive',['Démarches','Sources','À vérifier','Questions'],archive)+[
 ()=>`<div class="sheet pad mt found"><div class="eyebrow">28 décembre 2026 · État civil</div><h3>Quatorze actes, huit communes</h3><p>Les décès d’Yvette et de Juliette nomment les mêmes parents. Trois autres actes permettent de retrouver les aînés de Lucien. À Dieuze, trois naissances documentent la famille de Joseph Crouvoisier, garde du peloton 91. À Creutzwald, la naissance de Jean-Marie en 1946 confirme un quatrième enfant.</p><div class="row"><button class="btn" data-dossier="originesbreyer" data-section="75">Les sœurs Breyer</button><button class="btn" data-dossier="fratries" data-section="0">Chez Émile et Rose</button><button class="btn" data-dossier="liliane" data-section="0">Le foyer de Dieuze</button><button class="btn" data-dossier="liliane" data-section="7">Jean-Marie à Creutzwald</button></div><p class="mt"><a href="${e(S.CIV28Y.url)}" target="_blank" rel="noopener noreferrer">Dix actes et leurs références ${ic('external')}</a> · <a href="${e(S.DIE31.url)}" target="_blank" rel="noopener noreferrer">Les trois naissances de Dieuze ${ic('external')}</a></p></div><p class="mt">${openRequests.length} modèles en français et en allemand. Chaque demande peut être modifiée avant de la copier.</p><div class="letters mt">${openRequests.map(([i,w,t,d])=>`<button data-letter="${i}"><small>${w}</small><span><b>${glue(t)}</b><span>${glue(d)}</span></span>${ic('next')}</button>`).join('')}</div>`,
 ()=>`<div class="sheet pad mt"><label class="find">${ic('search')}<input id="filter" type="search" aria-label="Filtrer les références" autocomplete="off" placeholder="Nom, commune, journal ou année"></label><div id="source-results">${sourceResults()}</div></div>`,
 ()=>reviewPage()+`<div class="sheet pad mt"><h2>Autres questions</h2><div class="issue"><h3>Les deux familles de Rose Walter</h3><p>Le couple Walter et Wussler est probable. Les deux identités proposées à Berghaupten restent possibles. Le mariage de 1928 et les décès de 1951 et 1952 pourraient départager les homonymes.</p><button class="under" data-branch="13">Explorer les deux branches ${ic('arrow')}</button></div>${[[14,'Deux mariages Crouvoisier à Riedseltz','La table confirme le 22 mai 1923, n° 6. Comparer les parents des mariés à ceux du mariage n° 5 du 4 mai 1929 pour établir si Joseph et Eugène Hubert étaient frères.'],[32,'Une date en janvier ou en juin','Le mariage à Sarrelouis en 1820 pourrait contenir un extrait de baptême de Joachim.'],[145,'Deux mères proposées','Le registre militaire nomme Élisabeth Muller. Pour savoir si le soldat est le mari de Catherine Mathieu, comparer son matricule au mariage de 1815 et au décès de 1860 à Saint-Avold.'],[5029,'Une double mention','Comparer Thilman Manck et Suzanne Christina au couple Thiel Mänck et Christina avant de valider la branche d’Adam.'],[8459,'Le mariage de Mayeten','Une naissance vers 1550 et un mariage vers 1560 forment une chronologie incohérente. Les six fiches qui dépendent de ce lien sont isolées.'],[135344,'Une piste vers 1410','L’arbre de Hans-Martin Rupp évoque Gerstlis von Ensdorf. Aucun acte vérifié ne permet d’affirmer cette ascendance.']].map(([n,t,d])=>`<div class="issue"><h3>${t}</h3><p>${d}</p>${member(P[n])}</div>`).join('')}</div>`,
 asksPage][archive]()}
function help(){modal('Explorer Racines',`<svg class="logo" viewBox="0 0 668 241" role="img" aria-label="Racines"><use class="oak" href="#logo-oak"/><use class="word" href="#logo-word"/></svg><p>Le R est un chêne. Ses quatre feuilles sont Nicolas, Elisabeth, Emilie et Magali. Ses deux racines sont Gérard et Chantal.</p><h3>Lire l’arbre</h3><p>Au-dessus du sol, le feuillage réunit Nicolas, Elisabeth, Emilie et Magali, puis leurs enfants. En dessous, les racines partent de Gérard et de Chantal, et chaque anneau remonte d’une génération. Les années écrites le long du sol, à droite, donnent la naissance médiane de chaque anneau. Un signe + indique un parent à identifier.</p><h3>Choisir une personne</h3><p>Un clic sur un nom place la personne au centre. Ses ancêtres s’enracinent sous le sol, le père à gauche et la mère à droite, avec leurs dates et leur âge quand la place le permet. Les racines s’étalent là où des ancêtres sont connus. Un petit chevelu au bout d’un nom annonce que la lignée continue plus loin. Un bourgeon + marque un parent à identifier. Au-dessus, le tronc monte d’enfant en enfant jusqu’à Nicolas, Elisabeth, Emilie et Magali. Les feuilles de chaque côté sont les frères et sœurs, avec leurs enfants quand la place le permet. Pour un oncle ou une cousine, le tronc suit ses propres descendants.</p><p>Les deux interrupteurs montrent ou cachent ses descendants et ses ancêtres. Le petit éventail en haut à gauche situe la personne et ramène à toute la famille. La fiche dit ce qui nous relie à elle et son âge au décès. La flèche de retour rétablit la vue précédente. La loupe ou la touche / retrouve une personne, un lieu, un métier ou un passage des dossiers familiaux. Dans Famille, choisissez Autres générations pour explorer les fratries anciennes et récentes.</p><h3>Retrouver un nom, un lieu, une histoire</h3><p>La recherche accepte les orthographes voisines, comme Schmitt et Schmidt ou Trunzler et Truntzler. Elle rapproche aussi les prénoms français et allemands. En cherchant Pierre Mang, on trouve Peter Mang. Les lieux, les métiers, les photographies et les récits répondent aussi, avec la phrase où se trouve le mot. Le bouton Retour ramène à la liste.</p><h3>Comprendre les couleurs</h3><p>Chaque grand-parent donne sa couleur à une branche, en bleu du côté de Gérard, en or et cuivre du côté de Chantal. Les hachures signalent un lien à vérifier dans cette lignée. En 3D, suivez les pointillés. Décochez « Hypothèses » pour masquer ces branches dans l’arbre et la chronologie. Les autres fiches restent de valeur variable. Consultez leurs sources.</p><h3>Quand afficher une hypothèse ?</h3><p>Une filiation est probable quand plusieurs indices concordent sur la famille, les lieux et les dates. Une identité reste possible si les documents situent le bon foyer sans distinguer tous les homonymes. Dans ce cas, les deux fiches restent séparées. Un nom seul ou une contradiction majeure ne suffit pas pour prolonger la branche. Les <button class="under" data-archive="2">points à vérifier</button> indiquent quel acte rechercher.</p><h3>Zoom et vue 3D</h3><p>Pincez l’éventail ou utilisez les boutons + et −. En 3D, faites glisser pour tourner et touchez un point pour ouvrir la fiche. La sélection éclaire un chemin en or. Le pourcentage rétablit la vue initiale. La 3D nécessite WebGL.</p><h3>Numéros Sosa</h3><p>Les quatre enfants partagent le n° 1, car ils ont les mêmes ancêtres. Le père de chaque personne porte en principe le double de son numéro, la mère le double plus un. Une personne peut apparaître à plusieurs endroits. Sa fiche rassemble alors les chemins.</p><button class="pill mt" data-act="about">Méthode et crédits</button>`)}
function about(){modal('Méthode et crédits',`<p>Le fonds rassemble ${thousands(people.length)} fiches dans l’ascendance, la fratrie comprise, et ${thousands(kinList.length)} proches. <button data-kin="2" class="under">Retrouver les proches par nom ou par famille</button>. <a href="https://github.com/nclsppr/racines/tree/main/archives/fonds" target="_blank" rel="noopener noreferrer">Ouvrir les documents de famille et les transcriptions</a>. Certains ancêtres apparaissent par plusieurs chemins, pour un total de ${Object.values(paths).flat().length} positions. La profondeur de 18 générations inclut des pistes sans preuve d’état civil.</p><h3>Lire les sources</h3><p>Les copies intégrales, les relevés de l’Insee, les souvenirs et les arbres publiés n’apportent pas le même degré de certitude. Plusieurs arbres peuvent recopier une seule information. Les dates conservées dans les notes permettent de retrouver les divergences.</p><details class="mt"><summary>Registres et crédits de recherche</summary><p>Une table peut donner la date de déclaration. Le registre permet de retrouver celle du décès et de savoir qui a signé. <a href="https://github.com/nclsppr/racines/blob/main/archives/Registres-2027-01-02.md" target="_blank" rel="noopener noreferrer">Lire les actes et les vérifications du 2 janvier 2027</a>.</p><p>Les images viennent des Archives de Paris, des Archives d’Alsace, du Staatsarchiv Freiburg et du Tiroler Landesarchiv. Les index sont de Filae et de l’association LISA. Les guides suivants ont aidé à choisir les collections et à lire les actes.</p><ul style="overflow-wrap:anywhere">${data.researchCredits.map(line=>`<li>${e(line)}</li>`).join('')}</ul></details><h3>Les parents d’Yvette</h3><p>Les actes de décès d’Yvette à Forbach et de Juliette à Creutzwald nomment les mêmes parents, Guillaume Breyer et Marie Kupper. Ce couple donne accès à ${people.filter(p=>p.breyer).length} fiches. Les générations plus anciennes demandent chacune leurs propres preuves.</p><h3>Quatre liens à vérifier</h3><p>${people.filter(p=>p.hyp).length} fiches dépendent de l’identité des parents de Liliane. Jean Leydinger et Marguerite Mohr sont les parents probables d’Émile. Georges Walter et Anne Wussler sont les parents présumés de Rose Walter. Six autres passent par Mayeten Breinings. Un filtre permet de les écarter. Les autres filiations peuvent aussi demander des vérifications.</p><h3>Iconographie</h3><p>Les 23 photographies de famille proviennent des documents de décembre 2014. La <a href="https://commons.wikimedia.org/wiki/File:Puits_de_Reumaux.jpg" target="_blank" rel="noreferrer">photographie du puits Reumaux</a> est d’Alain meier, 3 octobre 2017, Wikimedia Commons, <a href="https://creativecommons.org/licenses/by-sa/4.0/" target="_blank" rel="noreferrer">CC BY-SA 4.0</a>. Les paysages, les métiers et la scène minière sont des illustrations. Les scènes sont imaginées et les personnages anonymes. Le logo a été redessiné en vectoriel pour rester net à toutes les tailles.</p><h3>Carte et technique</h3><p>Les points de la carte représentent des lieux approximatifs. Communes françaises d’après l’<a href="https://geo.api.gouv.fr/" target="_blank" rel="noreferrer">API Géo</a> et contours départementaux d’après <a href="https://github.com/gregoiredavid/france-geojson" target="_blank" rel="noreferrer">France GeoJSON</a>, Grégoire David, données IGN, Licence Ouverte. Lieux historiques et allemands placés approximativement. Les ressources graphiques sont intégrées. Aucun suivi de navigation.</p><details class="mt"><summary>Licences · Three.js, Barlow et EB Garamond</summary><pre>${e($('#credits').content.textContent)}</pre></details>`)}

