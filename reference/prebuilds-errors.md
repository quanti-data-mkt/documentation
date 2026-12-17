# Erreurs dans les descriptions des prebuilds

Les descriptions des prebuilds (`<sku>/prebuilds/*.json`, champs `description`,
`purpose` et `databaseMetaData.description` des colonnes) sont désormais publiées telles
quelles dans la documentation, en anglais et en français, sur chaque fiche connecteur.
Une erreur dans un JSON devient donc une erreur visible par les clients.

Relevé fait sur `origin/main` du dépôt des connecteurs (commit b625b92, 16/12). Une
fois corrigé et mergé, la doc se régénère avec `scripts/build_report_sections.py` (dépôt
documentation).

## 1. Faux sur le fond (à corriger en priorité)

| Connecteur | Fichier(s) | Colonne | Problème | Correction proposée |
|---|---|---|---|---|
| amazon-sp | `sales_traffic_by_date.json` | `refund_rate` | « dividing unitsOrdered by unitsRefunded » : division à l'envers | « dividing unitsRefunded by unitsOrdered » |
| amazon-sp | `sales_traffic_by_asin.json` | `browser_page_views_percentage`, `browser_page_views_percentage_b2b` | Vues **navigateur** rapportées au total des vues **mobiles** (copier-coller de la colonne mobile) | « …relative to the total number of browser page views… » |
| amazon-sp | `sales_traffic_by_asin.json` | `browser_page_views_b2b` | Libellé « Browser page views are… », alors que la version `sales_traffic_by_date` dit « Browser B2B page views » | Aligner sur « Browser B2B page views are… » |
| amazon-ads | `st_adgroup_report`, `st_campaign_report`, `st_targeting_report` | `new_to_brand_purchases_views` | « new to **branch** purchases » | « new-to-brand purchases » |
| tiktok | `adgroup_history.json` | `next_day_retention` | « Day 2 retention ratio (conversion_bid_price / deep_cpa_bid) » : la formule est un ratio d'enchères, pas une rétention | Vérifier dans la doc TikTok ce que porte le champ, puis réécrire |
| lengow | `marketplace.json`, `order.json` | `marketplace_country`, `marketplace_country_iso2` | « ISO 3166-2 country code » : la norme 3166-2 code les subdivisions, pas les pays | « ISO 3166-1 alpha-2 country code » |
| google-ads-transparency | `creative_stats.json` | `advertiser_location` | Même erreur : « ISO 3166-2 code, e.g. FR » | « ISO 3166-1 alpha-2 code, e.g. FR » |
| criteo | `statistics.json` | `revenue_generated_all_pc_30d_pv_24h`, `cost_per_order_all_pc_30d_pv_24h`, `e_cos_all_pc_30d_pv_24h` | « combining 30-day and 24-hour views » : il manque post-click / post-view | « …30-day post-click and 24-hour post-view » |

## 2. Texte non destiné aux clients

| Connecteur | Fichier(s) | Colonne | Problème | Correction proposée |
|---|---|---|---|---|
| youtube-analytics | 54 prebuilds (`channel_*`, `content_owner_*`, `playlist_*`) | `purpose` du rapport | En français dans la version anglaise : « Rapport YouTube Analytics : Channel Video - … » | « YouTube Analytics report: Channel Video - … » |
| prestashop-api | `currency.json` | `active` | En français : « Devise active (1/0) » | « Whether the currency is active (1/0) » |
| pinterest | `pin_history.json` | `board_owner_username` | Note de dev : « …not confirmed in sandbox » | Vérifier en prod, puis retirer la mention |
| axeptio | `vendors.json`, `vendor_solutions.json` | `creator_id` | « (duplicate of created_by) » : la colonne est-elle utile ? | Supprimer la colonne ou expliquer la différence |
| amazon-ads | `sb_keyword_history`, `sb_search_term_report`, `sb_targeting_report`, `sp_keyword_history`, `sp_search_term_report`, `st_targeting_report` | `match_type` | Marqueur brut `>[NOTE]` copié de la doc Amazon | Retirer le marqueur, garder la phrase |

## 3. Coquilles

| Connecteur | Fichier(s) | Colonne | Texte | Correction |
|---|---|---|---|---|
| amazon-ads | 9 rapports `sb_*` et `sd_*` | `add_to_cart_rate` | « divididing » | « dividing » |
| amazon-ads | 14 rapports `sb_*`, `sd_*`, `sp_*`, `st_*` | `date` | « ocurred » | « occurred » |
| amazon-ads | 6 rapports `sp_*` | `purchases_same_sku14d` | « puchasesPromoted » | « purchasesPromoted » |
| amazon-ads | `sb_purchased_product_report.json` | `units_sold14d` | « an click » | « a click » |
| amazon-ads | 5 rapports `sb_*` | `new_to_brand_detail_page_view_rate` | « dividing newToBrandDetailPageViews / impressions » | « dividing newToBrandDetailPageViews by impressions » |
| amazon-ads | 12 rapports `sb_*`, `sp_*`, `st_*` | `campaign_budget_type` | « One of daily or lifetime. » (phrase sans sujet) | « Budget type: daily or lifetime. » |
| pinterest | `campaign_report.json`, `pin_promotion_report.json` | `repin_2` | « saved saved instances » | « saved instances » |
| crux | `core_web_vitals.json`, `core_web_vitals_weekly.json` | `inp_needs_improvement` | « a Interaction to Next Paint » | « an Interaction to Next Paint » |
| csp | `csp_france_iris.json` | `pct_artisans` | « commercants » | « commerçants » (libellé INSEE) |

## Pour aller plus vite

Un `grep` sur le texte cité dans la colonne « Texte » ou « Problème » retrouve toutes
les occurrences : les descriptions Amazon Ads sont recopiées à l'identique dans chaque
rapport.
