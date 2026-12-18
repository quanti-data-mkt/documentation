# Écrire et traduire une page

Ce guide n'est pas publié (absent de `SUMMARY.md`).

## Où sont les pages

- **Anglais** : à la racine (`connectors/…`, `server-side-tagging/…`), navigation dans
  `SUMMARY.md`. C'est la langue de référence.
- **Français** : dans `fr/`, **au même chemin** que la page anglaise, navigation dans
  `fr/SUMMARY.md`. Une page sans version française est servie en anglais sous `/learn/fr`.
- L'adresse publique d'une page vient de la navigation, pas du chemin du fichier :
  `scripts/build_page_urls.py` la calcule dans `reference/page-urls.json`. Ces adresses
  sont un contrat : ne pas les changer, ou prévoir une redirection
  (`redirects` dans `site/astro.config.mjs`).

## Règles d'écriture

- Marque : **`QUANTI:`**, avec les deux-points, sans espace avant. Ne pas finir une
  phrase dessus, jamais « QUANTI: : ». Pas dans les URL, le code, les e-mails.
- **Pas de tiret long ni de demi-cadratin** (— –) dans un texte nouveau : virgule,
  deux-points, parenthèses. Exception : les titres de fragments d'aide
  `### clé — Titre`, dont le format est imposé (voir plus bas).
- Ton : précis, direct, sans superlatif. Une page dit ce que fait le produit, où trouver
  une valeur, et l'erreur classique.
- Libellés d'interface (boutons, champs, menus) en **gras**, tels qu'à l'écran, en
  anglais, y compris dans les pages françaises (le produit est en anglais).
- Pas de noms de concurrents, rien d'inventé (cf. `CLAUDE.md`).

## Syntaxe GitBook utilisée

`{% hint style="info|warning|danger|success" %}`, `{% stepper %}` / `{% step %}`,
`{% tabs %}` / `{% tab title="…" %}`, `{% columns %}`, `<details><summary>`,
tableaux Markdown, blocs ```` ```mermaid ````. Tout cela est converti pour `/learn` par
`site/scripts/import_gitbook.py`. Un `<mark>` dans un titre est retiré sur `/learn`.

Liens : relatifs vers le fichier `.md` (`../concepts/project.md#ancre`). Écrire
l'ancre **telle que GitBook la calcule** (titre en minuscules, ponctuation retirée,
espaces en tirets, un seul tiret de suite). L'import la traduit pour `/learn`. Depuis
une page française, l'ancre anglaise est acceptée : l'import prend le titre de même
position dans la page française.

## Modèle d'une fiche connecteur

Référence : `connectors/sales-analytics-connectors/pipedrive.md`.

```
# <Nom du connecteur>
(intro : ce que le connecteur charge, en deux phrases)
## Prerequisites
## Setup Instructions          (stepper, libellés d'écran en gras)
## Pre-built reports           ← GÉNÉRÉ, voir ci-dessous
## Custom reports              (si le connecteur en accepte)
## Scheduling
## Troubleshooting
```

Sur `/learn`, l'import ajoute en tête un **menu des rapports** (au moins deux
rapports, groupés par table de dimensions / de faits) et laisse les listes de
colonnes dépliées. Rien à écrire pour ça.

### La section « Pre-built reports » est générée

`scripts/build_report_sections.py` l'écrit entre deux commentaires
(`<!-- Pre-built reports: written by … -->` … `<!-- End of the pre-built reports -->`)
à partir des définitions du dépôt des connecteurs (`<sku>/prebuilds/*.json` :
nom, description, `purpose`, table, colonnes).

- **Une erreur dans une description de rapport se corrige dans le connecteur**, pas
  dans la page. Liste des erreurs connues : `reference/prebuilds-errors.md`.
- Mise à jour : `git fetch` dans le dépôt des connecteurs, puis
  `python3 scripts/build_report_sections.py --refresh <dépôt connecteurs>`, puis
  sans option, puis `--check`.
- Les fragments d'aide `### clé — Titre` et les `{% hint %}` d'une ancienne section
  sont conservés par le script.
- Pipedrive est écrit à la main (même format, avec des jointures) : le script le
  laisse de côté.

### Catalogue des connecteurs

`reference/connectors.json` est la source unique (une ligne par carte, avec ses
catégories). `python3 scripts/build_connector_pages.py` réécrit les pages catalogue,
`--check` vérifie qu'elles sont à jour. Un nouveau connecteur avec une page doit y
figurer, sinon il n'a pas de carte.

### Fragments d'aide contextuelle

Un titre `### clé — Titre` est lu par le panneau d'aide du produit via
`reference/help-map.json`. Ne pas renommer ces titres sans mettre à jour le manifeste.
Détail : [writing-help.md](writing-help.md).

## Traduire en français

Méthode : traduction fidèle, page par page, à la main ou par un agent qui écrit
lui-même (pas de service de traduction automatique).

- **Même structure** : mêmes balises GitBook (y compris `title="…"`, non traduit), mêmes
  blocs de code, tableaux, titres, images, liens. Seuls le texte, les textes de lien et
  les `alt` se traduisent ; dans `description:` du frontmatter, la valeur seulement.
- **On ne traduit pas** : code, identifiants (tables, colonnes, champs, API, types),
  libellés d'interface, noms de produits (Pre-built Reports, Track, Connect, Store,
  Activate, Ask AI, Semantic Layer, BigQuery, Snowflake, ClickHouse, reverse ETL), le H1
  s'il n'est que le nom du connecteur.
- Vouvoiement, impératif dans les étapes (« Cliquez sur **Next** »). Typographie
  française : espace avant `: ; ? !`, « guillemets », titres en minuscules sauf le
  premier mot.
- On ne corrige rien en traduisant : une erreur de la source se signale à part.
- Contrôle : `python3 scripts/check_fr.py <fichier listant les chemins anglais>` compare
  chaque page française à sa source (balises, code, tableaux, titres, liens, tirets
  longs, marque). Faux positifs connus : libellés d'écran contenant « Quanti »,
  `QUANTI Integration` (valeur Stripe), chemins d'images.
- Après une traduction : `python3 scripts/fr_sync.py` (liens et retard de traduction).
- Une page signalée en retard alors que le changement anglais n'appelle aucune
  traduction (coquille) : vérifier la page française, puis
  `python3 scripts/fr_sync.py --reviewed <chemin anglais>`. L'empreinte de la page
  anglaise est notée dans `reference/fr-reviewed.json` ; l'alerte revient au
  prochain changement de l'anglais.

Textes des rapports : `reference/prebuilds.fr.json` (texte anglais → texte français).
Un texte absent sort en anglais ; `build_report_sections.py --missing <fichier>` liste
ce qui manque, `python3 scripts/check_pb.py <entrée> <sortie>` contrôle une traduction.

### Glossaire

| Anglais | Français |
|---|---|
| data warehouse, dataset | data warehouse, dataset |
| connector, reverse connector | connecteur, connecteur reverse |
| sync, to sync, auto-sync | synchronisation, synchroniser, synchronisation automatique |
| sync period | fréquence de synchronisation |
| lookback window | fenêtre de rattrapage (lookback window à la 1re occurrence) |
| historical data recovery | récupération de l'historique |
| pre-built report | pre-built report (gardé) |
| custom report | rapport personnalisé |
| prerequisites, setup instructions, setup guide | prérequis, instructions de configuration, guide de configuration |
| troubleshooting | dépannage |
| primary key | clé primaire |
| insert / replace / upsert mode | mode insert / mode replace / mode upsert |
| dimension table, fact table | table de dimensions, table de faits |
| credentials, API key, token, permissions | identifiants, clé API, jeton, autorisations |
| account, ad account | compte, compte publicitaire |
| campaign, ad group, ad, ad set | campagne, groupe d'annonces, annonce, ensemble de publicités |
| reach, frequency | couverture, répétition |
| revenue | chiffre d'affaires |
| timestamp | horodatage |
| dashboard | tableau de bord |
| rate limit | limite de débit |
| plan (Free, Pro…) | offre (Free, Pro…) |
| webhook, endpoint | webhook, point d'entrée (endpoint) |

Exemple de `description:` : « Connectez X à QUANTI: en suivant notre guide de
configuration. » (et non « … pour connecter X à QUANTI:. », qui finit sur la marque).
