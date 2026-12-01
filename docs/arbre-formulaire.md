# Arbre des choix du formulaire de demande de ressources CCIAM

Parcours du formulaire ([index.html](../index.html)), étape par étape.
Seule l'étape « Type d'accès » fait bifurquer le parcours ; les autres étapes
sont communes à toutes les demandes.

★ = obligatoire

```
Demande de ressources CCIAM
│
├─ 1. Projet
│    ├─ Acronyme ★ (20 car.)
│    └─ Titre ★ (200 car.)
│
├─ 2. Responsable
│    ├─ ORCID (facultatif, clé de contrôle vérifiée) ──► « Remplir depuis ORCID » (API publique)
│    │     remplit nom/prénom (et courriel s'il est public), propose la fonction
│    │     et le laboratoire RNSR ; ne remplace jamais un champ déjà rempli
│    ├─ Prénom ★, Nom ★, Courriel ★, Téléphone
│    ├─ Fonction ★ ── PR │ MCF │ DR │ CR │ IR │ IE │ Autre poste permanent
│    ├─ Laboratoire ★
│    │     ├─ Recherche dans le RNSR (sigle, nom, n° d'unité, ville)
│    │     └─ ☐ « non référencée » ──► nom saisi librement ★
│    └─ ☐ Poste permanent à AMU ou dans un établissement partenaire ★
│
├─ 3. Équipe
│    ├─ Responsable (inclus d'office, modifiable à l'étape 2)
│    └─ Personnes ajoutées ── nom ★ + courriel valide ★ pour chacune
│         ├─ Statut ── Permanent·e │ Post-doctorant·e │ Doctorant·e │ Stagiaire M1/M2 │ Ingénieur·e CDD │ Collaborateur·rice externe
│         └─ ORCID (facultatif) ──► remplit nom/prénom (et courriel s'il est public), propose le statut
│
├─ 4. Projet scientifique
│    ├─ Nature du projet ★
│    │     ├─ Recherche académique
│    │     ├─ Projet collaboratif (avec un partenaire socio-économique)
│    │     │     └──► Nom du partenaire socio-économique ★
│    │     ├─ Prestation de service ──► Bénéficiaire de la prestation ★
│    │     └─ Service à une plateforme AMU ──► Nom de la plateforme AMU ★
│    ├─ Description ★ (1 500 car.)
│    ├─ Mots-clés ★ (au moins 1)
│    ├─ Comité thématique GENCI ★ ── CT1 … CT10
│    └─ Données  (pour tous les types d'accès)
│         ├─ Données de santé ? ★
│         │     ├─ Non
│         │     └─ Oui ──► Précisions ★ (nature, origine, autorisations ; 500 car.)
│         └─ Données personnelles (RGPD) ? ★
│               ├─ Non  (données entièrement anonymisées incluses)
│               └─ Oui ──► Précisions ★ (nature, registre des traitements, DPO ; 500 car.)
│
├─ 5. Type d'accès ★ ──► 6. Configuration ───── seul vrai embranchement
│    │
│    ├─ A. Accès découverte  (≤ 5 000 h éq. CPU, 6 mois, non renouvelable)
│    │    ├─ Heures CPU / Heures GPU   (1 h GPU = 120 h CPU ; total ★ > 0 et ≤ 5 000)
│    │    ├─ Date de début souhaitée
│    │    └─ Objectif du test ★ (500 car.)
│    │
│    ├─ B. Accès production  (session : dépôt avant le 31/01/2027)
│    │    ├─ Heures CPU / Heures GPU   (total ★ > 0)
│    │    └─ Justification du volume ★ (500 car.)
│    │
│    └─ C. Machines virtuelles (à modifier)
│         ├─ Image ★ ── Ubuntu 24.04 │ Rocky 9 │ Ubuntu + CUDA 12 │ JupyterHub │ RStudio Server
│         ├─ Gabarit ★ ── Petit │ Moyen │ Grand │ GPU
│         ├─ Nombre de VM ★ (1 à 20)
│         ├─ Durée ★ ── 1 │ 3 │ 6 │ 12 mois
│         ├─ Projet de rattachement ★ ── Aucun │ 4D-omics │ Mesosud Santé │ Massilia
│         │     └─ présélectionné si le labo (étape 2) = INT ou Institut Laënnec → 4D-omics
│         │        (avertissement si le choix diffère)
│         └─ Usage prévu (500 car.)
│
├─ 7. Publications ── 1 à 5, au moins 1 ★
│    ├─ Article ──► DOI (vérifié via Crossref / doi.org) ou référence libre
│    └─ Brevet ──► n° de publication (format contrôlé, liens Espacenet / Google Patents)
│
├─ 8. Méthodes et autres ressources
│    ├─ Logiciels ── ORCA 6 │ Gaussian 16 │ VASP │ CP2K │ Quantum ESPRESSO │ GROMACS │ LAMMPS │ VeloxChem │ PyTorch │ OpenFOAM
│    ├─ Bibliothèques ── MPI │ OpenMP │ BLAS / LAPACK │ Intel MKL │ ScaLAPACK │ FFTW │ HDF5 │ NetCDF │ PETSc │ CUDA │ cuDNN │ Boost │ Eigen │ NumPy / SciPy
│    │     └─ autres bibliothèques, avec leurs versions (300 car.)
│    ├─ Méthodes numériques ★ (500 car.)
│    └─ Autres ressources ── ☐ GENCI ☐ EuroHPC ☐ Autre mésocentre + précisions (500 car.)
│
└─ 9. Récapitulatif ── ☐ Charte acceptée et engagement à citer le mésocentre ★ ──► Envoi (réf. CCIAM-AAAA-{A|B|C}nnnn)
```

## Où modifier

- Laboratoires rattachés à un projet (4D-omics, Mesosud Santé, Massilia) :
  table `PROG_LABS` dans `index.html`.
- Annuaire RNSR : `python3 scripts/maj_rnsr.py` régénère `rnsr-data.js`.
- Logiciels et bibliothèques proposés : listes `SW` et `LIBS` dans `index.html`.
- Numéro de version du titre : mis à jour par le hook `.githooks/pre-commit`.
