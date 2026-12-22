# Dépôt documentation QUANTI:

Ce dépôt publie la documentation sur **https://www.quanti.io/learn** (Astro Starlight),
à chaque push sur `main` (workflow `learn-preview.yml`, ~1 min). `preprod.quanti.io/learn`
sert le même dossier : ce n'est pas une étape de recette.

docs.quanti.io (GitBook) redirige en 301 vers `/learn` (nginx du dépôt `website`).
GitBook peut encore se synchroniser sur `main`, mais plus personne ne le voit.

Ce fichier n'est pas publié : comme `contributing/`, il est absent de `SUMMARY.md`.

## Règles d'or

- 🚨 **Ne jamais merger sur `main` sans l'accord explicite de Jérôme.** Un push sur
  `main` publie aussitôt en production. On travaille sur une branche, PR vers `main`.
- **Rien d'inventé.** Un fait vient de la doc existante, du code, d'une mesure ou de
  quelqu'un qui l'a constaté. Une explication plausible et fausse passe la relecture.
- **Pas de nom de concurrent** dans un contenu nouveau (« un autre hébergeur »…).
- **Pas de secret** : le dépôt est public.
- **Ne jamais commiter `site/relay/webflow.json`** (modification locale de Webflow).
- **Sections générées : ne pas les éditer à la main.** Les rapports d'une fiche
  connecteur, les pages catalogue et tout `site/src/content/` sont réécrits par des
  scripts ; on modifie la source, puis on relance le script.
- **`/learn` est indexé** (`LEARN_INDEXABLE=1` dans la CI, ouvert le 2026-12-22).

## Guides

- [contributing/writing-pages.md](contributing/writing-pages.md) : écrire et traduire une
  page, modèle de fiche connecteur, rapports pré-construits, glossaire français.
- [contributing/learn-site.md](contributing/learn-site.md) : le site `/learn` (import,
  build, SEO, contrôles, déploiement), et l'ordre des scripts à lancer.
- [contributing/writing-help.md](contributing/writing-help.md) : l'aide contextuelle du
  produit (les « ? »).
