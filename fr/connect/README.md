---
description: "Amenez vos données marketing, ventes et analytics dans votre data warehouse avec les connecteurs QUANTI:, et recevez vos événements en temps réel par webhook."
layout:
  width: wide
  title:
    visible: true
  description:
    visible: true
  tableOfContents:
    visible: true
  outline:
    visible: false
  pagination:
    visible: false
---

# Connect : les connecteurs de données marketing pour votre data warehouse

<div align="left"><figure><img src="../.gitbook/assets/product-connect.svg" alt="Connect" width="48"><figcaption></figcaption></figure></div>

Connect amène vos données marketing dans votre data warehouse : plateformes publicitaires, outils analytics, outils de vente et de gestion, fichiers et bases de données. Les webhooks temps réel reçoivent les événements au moment où ils se produisent.

<figure><picture><source srcset="../.gitbook/assets/connect-overview_dark.svg" media="(prefers-color-scheme: dark)"><img src="../.gitbook/assets/connect-overview.svg" alt="Les connecteurs synchronisent les données de vos plateformes dans votre data warehouse selon un planning. Les webhooks temps réel reçoivent les événements de tout autre outil sur un point d'entrée HTTPS dédié et les écrivent dans votre data warehouse."></picture><figcaption></figcaption></figure>

## Deux façons d'amener vos données

{% columns %}
{% column width="50%" %}
### Les connecteurs

Connectez un compte : chaque synchronisation crée des tables prêtes à l'emploi dans votre data warehouse, les Pre-built Reports du connecteur, par exemple les campagnes publicitaires ou les performances quotidiennes.

Les synchronisations se lancent à la main sur l'offre Free, tournent chaque jour à partir de l'offre Pro, et peuvent tourner chaque heure sur l'offre Enterprise.

<a href="https://docs.quanti.io/connect/connectors" class="button secondary">Tous les connecteurs</a>
{% endcolumn %}

{% column width="50%" %}
### Les webhooks temps réel

Un point d'entrée HTTPS dédié pour tout outil qui n'a pas de connecteur natif. QUANTI: génère l'URL, déduit le schéma de votre premier envoi de test, et achemine les données dans votre data warehouse.

Chaque envoi est inséré tel qu'il est reçu, sans transformation.

<a href="https://docs.quanti.io/connect/webhook-custom" class="button secondary">Webhooks temps réel</a>
{% endcolumn %}
{% endcolumns %}

## Ce que vous pouvez en faire

<table data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-cover data-type="image">Cover image</th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Recevoir les événements Shopify en temps réel</strong></td><td>Commandes, remboursements, clients, paniers, produits et stocks arrivent dans votre data warehouse au fil de l'eau, une table par événement.</td><td><a href="../.gitbook/assets/guide_webhook_shopify.svg">guide_webhook_shopify.svg</a></td><td><a href="https://docs.quanti.io/connect/webhook-custom/webhook-shopify">Recevoir les événements Shopify en temps réel</a></td></tr><tr><td><strong>Brancher un outil qui n'a pas de connecteur</strong></td><td>Événements CRM, alertes applicatives, formulaires web, notifications e-commerce : envoyez-les sur un point d'entrée HTTPS dédié.</td><td><a href="../.gitbook/assets/guide_webhook_custom.svg">guide_webhook_custom.svg</a></td><td><a href="https://docs.quanti.io/connect/webhook-custom">Brancher un outil qui n'a pas de connecteur</a></td></tr><tr><td><strong>Ajouter du contexte externe à vos analyses</strong></td><td>Calendrier, météo, données démographiques et économiques, à côté de vos propres données.</td><td><a href="../.gitbook/assets/guide_market_insights.svg">guide_market_insights.svg</a></td><td><a href="https://docs.quanti.io/connect/exogenous-connectors">Ajouter du contexte externe à vos analyses</a></td></tr></tbody></table>

## Parcourir les connecteurs

La documentation de référence est pour l'instant en anglais.

<table data-view="cards"><thead><tr><th width="48"></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><i class="fa-table-cells"></i></td><td><strong>Tous les connecteurs</strong></td><td>Tous les connecteurs, de A à Z.</td><td><a href="https://docs.quanti.io/connect/connectors">Tous les connecteurs</a></td></tr><tr><td><i class="fa-bullhorn"></i></td><td><strong>Marketing</strong></td><td>Plateformes publicitaires, réseaux sociaux, réseaux d'affiliation et outils d'emailing.</td><td><a href="https://docs.quanti.io/connect/marketing-connectors">Marketing</a></td></tr><tr><td><i class="fa-cart-shopping"></i></td><td><strong>Sales</strong></td><td>E-commerce, CRM, paiement, comptabilité et autres outils de gestion.</td><td><a href="https://docs.quanti.io/connect/sales-analytics-connectors">Sales</a></td></tr><tr><td><i class="fa-chart-line"></i></td><td><strong>Analytics</strong></td><td>Outils d'analytics web, app et produit.</td><td><a href="https://docs.quanti.io/connect/analytics-connectors">Analytics</a></td></tr><tr><td><i class="fa-puzzle-piece"></i></td><td><strong>Custom</strong></td><td>Fichiers, feuilles de calcul, bases de données, scrapers et vues construites dans votre data warehouse.</td><td><a href="https://docs.quanti.io/connect/custom-connectors">Custom</a></td></tr><tr><td><i class="fa-cloud-sun"></i></td><td><strong>Market Insights</strong></td><td>Du contexte externe pour vos analyses : calendrier, météo, données démographiques et économiques.</td><td><a href="https://docs.quanti.io/connect/exogenous-connectors">Market Insights</a></td></tr></tbody></table>

## Aller plus loin

<table data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-cover data-type="image">Cover image</th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Choisir comment les nouvelles lignes rencontrent l'existant</strong></td><td>Insert, replace ou upsert : la stratégie d'insertion décide si les données sont ajoutées, remplacées ou mises à jour dans vos tables.</td><td><a href="../.gitbook/assets/feature_insertion_strategies.svg">feature_insertion_strategies.svg</a></td><td><a href="https://docs.quanti.io/connect/data-insertion-strategies">Choisir comment les nouvelles lignes rencontrent l'existant</a></td></tr><tr><td><strong>Comprendre les dates, le lookback et les clés</strong></td><td>Dates et partitionnement, fenêtre de lookback, clés primaires.</td><td><a href="../.gitbook/assets/feature_data_concepts.svg">feature_data_concepts.svg</a></td><td><a href="https://docs.quanti.io/connect/fundamental-concepts">Comprendre les dates, le lookback et les clés</a></td></tr></tbody></table>

<a href="https://www.quanti.io/contact" class="button primary">Demander une démo</a>
