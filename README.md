# Site personnel de Brice Odilon BOIDJE

Site de chercheur bilingue (français / anglais), publié gratuitement par GitHub Pages.
Il se reconstruit tout seul à chaque modification : vous n'avez qu'à modifier
les fichiers du dossier **`donnees/`**.

## Où modifier quoi

| Je veux… | Fichier à modifier |
| --- | --- |
| ajouter un article ou mettre à jour les citations | `donnees/publications.yml` |
| ajouter un cours ou un support à télécharger | `donnees/enseignement.yml` (+ le PDF dans `assets/cours/`) |
| changer ma présentation, mes liens, mes domaines | `donnees/profil.yml` |
| modifier le parcours de la page CV | `donnees/cv.yml` |
| modifier les textes de la page Recherche | `donnees/recherche.yml` |
| changer la photo | remplacer `assets/img/photo.jpg` (image carrée) |
| changer le CV en PDF | remplacer `assets/docs/CV_Brice_Odilon_Boidje.pdf` |

## Ajouter un article (depuis le site de GitHub, sans rien installer)

1. Ouvrez `donnees/publications.yml` et cliquez sur le crayon (« Edit this file »).
2. Copiez un bloc complet, de `- titre:` jusqu'à la ligne `lien:`, et collez-le
   juste sous la ligne `articles:`.
3. Changez les valeurs. Gardez les guillemets et l'alignement de 2 espaces.
4. Cliquez sur **Commit changes**. Le site est à jour en une à deux minutes.

## Ajouter un support de cours

1. Dans le dossier `assets/cours/`, cliquez sur **Add file › Upload files** et
   déposez votre PDF (évitez les espaces et les accents dans son nom).
2. Dans `donnees/enseignement.yml`, sous le cours concerné, remplacez
   `supports: []` par :

   ```yaml
       supports:
         - nom: "Polycopié d'algèbre linéaire"
           fichier: "assets/cours/algebre_lineaire.pdf"
   ```

## Si le site ne se met pas à jour

Ouvrez l'onglet **Actions** du dépôt. Une croix rouge signale une erreur : cliquez
dessus, le message indique le fichier et la ligne à corriger (souvent un
guillemet ou un espace d'alignement oublié).

## Voir le site sur son ordinateur avant de publier (facultatif)

```
pip install jinja2 pyyaml
python outils/construire.py
```

puis ouvrez `_site/index.html` dans un navigateur.
