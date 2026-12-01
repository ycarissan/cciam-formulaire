# Formulaire de demande de ressources CCIAM

Démo du formulaire de demande de ressources de calcul du CCIAM
(accès découverte, accès production, machines virtuelles).

**Démo en ligne : https://ycarissan.github.io/cciam-formulaire/**

> Il s'agit d'une démonstration : aucune demande n'est réellement envoyée.
> Les brouillons sont enregistrés uniquement dans le navigateur.

## Contenu

| Fichier | Rôle |
|---|---|
| `index.html` | Le formulaire (sans bibliothèque externe ; charge `rnsr-data.js` et interroge en ligne Crossref / doi.org pour les DOI et ORCID pour les personnes) |
| `rnsr-data.js` | Annuaire des structures de recherche (RNSR), généré |
| `fr-esr-structures-recherche-publiques-actives.json` | Export brut du MESR, source de `rnsr-data.js` |
| `scripts/maj_rnsr.py` | Mise à jour de l'annuaire RNSR |
| `docs/arbre-formulaire.md` | Arbre des choix du formulaire (source) |
| `docs/arbre-formulaire.html` | Rendu mis en forme de l'arbre, lu depuis le `.md` : [voir en ligne](https://ycarissan.github.io/cciam-formulaire/docs/arbre-formulaire.html) (en local, passer par un serveur, voir ci-dessous) |
| `.githooks/pre-commit` | Met à jour le numéro de version du titre |
| `.nojekyll` | Demande à GitHub Pages de servir les fichiers tels quels (le `.md` doit rester lisible par la page de l'arbre) |

## Lancer en local

Ouvrir `index.html` dans un navigateur, ou servir le dossier :

```bash
python3 -m http.server 8000   # puis http://localhost:8000
```

La page de l'arbre des choix (`docs/arbre-formulaire.html`) doit être servie
ainsi (`http://localhost:8000/docs/arbre-formulaire.html`) : ouverte
directement depuis le disque, le navigateur l'empêche de lire le `.md`.

## Mettre à jour l'annuaire RNSR

```bash
python3 scripts/maj_rnsr.py           # télécharge l'export MESR et régénère rnsr-data.js
python3 scripts/maj_rnsr.py --local   # régénère à partir du JSON déjà présent
```

Données : structures de recherche publiques actives,
[data.enseignementsup-recherche.gouv.fr](https://data.enseignementsup-recherche.gouv.fr/explore/dataset/fr-esr-structures-recherche-publiques-actives/),
Licence Ouverte 2.0.

## Numéro de version

Le titre de la page affiche une version `v.AAAAMMJJHHMMSS`. Un hook git la
met à jour à chaque commit qui modifie `index.html` ou `rnsr-data.js`.
À activer une fois par clone :

```bash
git config core.hooksPath .githooks
```

## Publication

La démo est publiée par GitHub Pages depuis la branche `main` :
un `git push github main` met la page à jour.
