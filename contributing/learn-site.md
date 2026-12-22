# Le site `/learn` (Astro Starlight)

Ce guide n'est pas publié (absent de `SUMMARY.md`).

`/learn` publie la documentation, en anglais et en français, sur www.quanti.io (le
reste du site vient du dépôt séparé `quanti-data-mkt/website`, 100 % Astro statique).
Tout est dans `site/`. Il remplace GitBook : docs.quanti.io redirige vers `/learn`.

- Production : https://www.quanti.io/learn (anglais) et `/learn/fr` (français).
- Adresses : celles de docs.quanti.io, préfixées par `/learn`, **sans barre oblique
  finale** (`trailingSlash: 'never'`).

## Comment c'est construit

Les pages ne s'écrivent pas dans `site/` : elles sont **générées** depuis le
Markdown GitBook.

```
SUMMARY.md, fr/SUMMARY.md, pages .md
        │  python3 site/scripts/import_gitbook.py
        ▼
site/src/content/docs/**.mdx   site/src/sidebar.json   site/src/whats-new.json
site/public/ (images, og.png, favicon.png ; dossier non versionné)
        │  astro build
        ▼
site/dist/   →  contrôle des liens  →  serveur de recette
```

Ce que fait l'import (`site/scripts/import_gitbook.py`), en plus de la conversion :

- menu latéral = arbre de `SUMMARY.md` ; une page sans version française est sautée
  (Starlight sert l'anglais sous `/learn/fr`) ;
- page d'accueil : hero, recherche, « What's new » (lu dans l'historique git), encart
  démo, cartes produit du `README.md` ;
- cas d'usage Ask AI : `site/scripts/import_use_cases.py`, depuis
  `site/data/use-cases.*.json` (lignes `global` publiées, sans SQL ni prompt) ;
- fiches connecteur : menu des rapports en tête, colonnes dépliées (`reports()`) ;
- diagrammes Mermaid : `<pre class="mermaid">` dessiné dans le navigateur par
  `src/components/Mermaid.astro` (bibliothèque empaquetée, chargée seulement si la page
  a un diagramme ; le texte reste dans le HTML pour les robots) ;
- ancres : traduites du format GitBook au format Starlight, et de l'anglais vers le
  français par position du titre (`anchor_in()`) ;
- `<mark>` retiré des titres, `{…}` neutralisés pour MDX, code mis de côté.

⚠️ Tout fichier ajouté à `site/public` doit être copié par l'import : le dossier est
gitignoré et la CI repart de zéro.

## Ordre des scripts après une modification

Depuis la racine du dépôt :

```
python3 scripts/build_page_urls.py              # si SUMMARY.md a changé (adresses)
python3 scripts/build_connector_pages.py        # si reference/connectors.json a changé
python3 scripts/build_report_sections.py        # si les définitions des connecteurs ont changé
python3 scripts/fr_sync.py                      # après une modification d'une page traduite
python3 site/scripts/import_gitbook.py          # toujours : régénère /learn
```

Puis commit (sources **et** pages générées) sur une branche, PR vers `main`.

## Construire et vérifier en local

Le build tourne dans Docker (pas besoin de Node sur le poste) :

```
rsync -a --delete --exclude node_modules --exclude dist --exclude .astro --exclude relay \
  site/ /tmp/learn-build/
docker run --rm -v /tmp/learn-build:/app -w /app node:22-alpine sh -c "npm ci && npm run build"
python3 site/scripts/check_links.py /tmp/learn-build/dist
```

`check_links.py` échoue sur : lien vers une page ou un fichier absent, ancre
inexistante, lien du menu des rapports sans cible, liste de colonnes repliée. La CI
le lance avant de publier : un lien cassé bloque le déploiement.

Vérifier un rendu **sur une capture** (Chrome headless), pas seulement dans le HTML.

## SEO

Tout est dans `site/src/routeData.ts` (middleware de route Starlight) :

- titre « Page | Section | QUANTI: Docs » (la section saute si le titre dépasse ~65
  caractères) ;
- `canonical`, `hreflang` en / fr / x-default **seulement si la page française existe**
  (liste dans `src/translated.ts`) ;
- une page `/learn/fr` non traduite (repli anglais) pointe vers l'anglais en canonical,
  porte `noindex, follow` et sort du sitemap (filtre dans `astro.config.mjs`) ;
- Open Graph (`og.png`), JSON-LD : `BreadcrumbList` + `TechArticle`, `WebSite` sur
  l'accueil ;
- description : le `description:` du frontmatter, sinon le premier paragraphe.

Choix de langue : de **simples liens EN / FR** (`src/components/LanguageSelect.astro`),
suivis par les robots (`nofollow` vers une page française non traduite).

**Indexation ouverte** depuis le 2026-12-22 : la CI build avec `LEARN_INDEXABLE=1`.
Sans cette variable, toutes les pages portent `noindex, nofollow` (c'est le défaut en
local). Le sitemap `/learn/sitemap-index.xml` est déclaré dans le `robots.txt` du dépôt
`website`, et docs.quanti.io redirige en 301 vers les mêmes chemins sous `/learn`
(nginx du dépôt `website`). Reste à faire : `llms.txt`.

Redirections d'adresses supprimées : `redirects` dans `site/astro.config.mjs` (exemple :
`piano-analytics-1`). Astro écrit une page de renvoi (meta refresh + canonical), pas
un vrai 301.

## Déploiement

- Workflow `.github/workflows/learn-preview.yml`, à chaque push sur `main` (~35 s) :
  import, build, contrôle du nombre de pages, contrôle des liens, rsync vers la VM,
  vérification que la page répond. Pas d'étape de recette : preprod et production
  lisent le même dossier.
- La VM (`51.15.255.24`) n'accepte l'écriture que dans le dossier du site (compte
  `deploy`, `rrsync`), clé dans le secret GitHub `LEARN_DEPLOY_KEY`.
- `site/relay/` : ancien relais Webflow Cloud, déployé à la main, en voie d'abandon.
  Ne jamais commiter `site/relay/webflow.json`.

## Pièges connus

- **Astro 7** : le moteur Markdown par défaut (Sätteri) n'accepte plus les plugins
  remark/rehype. Les transformations se font dans l'import Python.
- **MDX** : une ligne HTML qui laisse une balise ouverte casse le parseur ; écrire
  chaque groupe HTML sur une ligne.
- Les ancres GitBook et Starlight diffèrent pour un titre à tiret long
  (`a-b` contre `a--b`) : l'import gère, mais un lien écrit à la main dans un composant
  doit utiliser la forme Starlight.
