# Dépôt documentation QUANTI:

Ce dépôt alimente **deux sites** à partir des mêmes pages Markdown :

| Site | Branche | Adresse | Publié par |
|---|---|---|---|
| GitBook (production) | `main` | https://docs.quanti.io | Git Sync GitBook, à chaque merge sur `main` |
| `/learn` (Astro Starlight, en recette) | `poc/starlight` | https://preprod.quanti.io/learn | workflow `learn-preview.yml`, à chaque push |

Ce fichier n'est pas publié : comme `contributing/`, il est absent de `SUMMARY.md`.

## Règles d'or

- 🚨 **Ne jamais merger sur `main` sans l'accord explicite de Jérôme.** Un merge publie
  aussitôt sur docs.quanti.io. On travaille sur `poc/starlight` (PR #44, en brouillon).
- **Rien d'inventé.** Un fait vient de la doc existante, du code, d'une mesure ou de
  quelqu'un qui l'a constaté. Une explication plausible et fausse passe la relecture.
- **Pas de nom de concurrent** dans un contenu nouveau (« un autre hébergeur »…).
- **Pas de secret** : le dépôt est public.
- **Ne jamais commiter `site/relay/webflow.json`** (modification locale de Webflow).
- **Sections générées : ne pas les éditer à la main.** Les rapports d'une fiche
  connecteur, les pages catalogue et tout `site/src/content/` sont réécrits par des
  scripts ; on modifie la source, puis on relance le script.
- **`/learn` reste en `noindex`** tant que `LEARN_INDEXABLE=1` n'est pas décidé.

## Guides

- [contributing/writing-pages.md](contributing/writing-pages.md) : écrire et traduire une
  page, modèle de fiche connecteur, rapports pré-construits, glossaire français.
- [contributing/learn-site.md](contributing/learn-site.md) : le site `/learn` (import,
  build, SEO, contrôles, déploiement), et l'ordre des scripts à lancer.
- [contributing/writing-help.md](contributing/writing-help.md) : l'aide contextuelle du
  produit (les « ? »).
