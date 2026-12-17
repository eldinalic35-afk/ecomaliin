# ÉcoMalin Premium — français

## Inclus
- Design responsive premium, accueil et navigation.
- Pages À propos, Contact, Mentions légales, Confidentialité.
- Recherche et filtres produits.
- Catalogue `data/products.json`.
- PWA / cache de base.
- GitHub Actions planifié chaque jour à 05:17 UTC pour synchroniser un flux CSV affilié autorisé.

## Installer dans le dépôt existant
1. Téléchargez et décompressez l'archive.
2. Dans votre dépôt `ecomaliin`, remplacez `index.html` et ajoutez tous les fichiers/dossiers de cette archive à la racine.
3. Vérifiez que `.github/workflows/sync-catalog.yml` est présent. Les dossiers cachés peuvent ne pas être visibles dans certains gestionnaires de fichiers.
4. Dans Settings > Pages, gardez `main` et `/ (root)`.
5. Ouvrez votre URL GitHub Pages. Actualisez le navigateur si l'ancienne version reste en cache.

## Activation de la synchronisation Awin (après approbation)
1. Obtenez l'accès éditeur Awin, puis rejoignez un annonceur et vérifiez que son flux produit est accessible.
2. Dans Awin, utilisez Toolbox > Create-a-Feed pour sélectionner les annonceurs et colonnes, puis copiez l'URL de téléchargement du flux CSV.
3. Dans GitHub : Settings > Secrets and variables > Actions > New repository secret.
4. Nom : `AWIN_FEED_URL`. Valeur : URL HTTPS de votre flux autorisé. Ne publiez jamais de clé ni de jeton dans le code.
5. Ouvrez Actions > Mise à jour du catalogue ÉcoMalin > Run workflow pour lancer un test manuel.
6. Contrôlez les noms, catégories, prix, images et liens avant d'exploiter les fiches.

Le script est volontairement inactif si le secret est absent. Il importe au maximum 500 produits et ne fonctionne qu'avec un CSV dont les colonnes correspondent aux champs recherchés. Les flux Awin varient selon les annonceurs : une adaptation des colonnes pourra être nécessaire.

## À savoir
- Le flux produit et la clé dédiée ne sont disponibles qu'après activation des accès appropriés dans Awin. L'API Publisher et la clé de flux produits sont deux identifiants distincts.
- Chaque annonceur peut exiger une candidature séparée.
- Les pages légales et contact sont des modèles à compléter avec les vraies coordonnées avant publication.
- Pas de paiement intégré et aucun revenu garanti.
