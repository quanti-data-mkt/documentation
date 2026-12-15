---
description: "Stockez vos données marketing dans un data warehouse BigQuery que QUANTI: gère pour vous, ou dans votre propre BigQuery, Snowflake ou ClickHouse."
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

# Store : un data warehouse managé, ou votre propre BigQuery, Snowflake ou ClickHouse

<div align="left"><figure><img src="../.gitbook/assets/product-store.svg" alt="Store" width="48"><figcaption></figcaption></figure></div>

Store est l'endroit où vivent vos données : dans un data warehouse BigQuery que QUANTI: gère pour vous, ou dans votre propre BigQuery, Snowflake ou ClickHouse, où vous gardez vos données, votre data warehouse et votre facture.

<figure><picture><source srcset="../.gitbook/assets/store-overview_dark.svg" media="(prefers-color-scheme: dark)"><img src="../.gitbook/assets/store-overview.svg" alt="Connect et Track écrivent dans votre data warehouse, que QUANTI: gère pour vous ou qui est votre propre BigQuery, Snowflake ou ClickHouse. Activate et Ask AI le lisent."></picture><figcaption></figcaption></figure>

## Deux façons de stocker

{% columns %}
{% column width="50%" %}
### Un data warehouse que nous gérons pour vous

QUANTI: provisionne et gère un data warehouse Google BigQuery pour votre compte. Aucun compte GCP et aucune mise en place d'infrastructure de votre côté.

Managed BigQuery est disponible sur toutes les offres. Les capacités de stockage et de calcul varient selon l'offre.

<a href="https://docs.quanti.io/store/managed-bigquery" class="button secondary">Managed BigQuery</a>
{% endcolumn %}

{% column width="50%" %}
### Votre propre data warehouse

QUANTI: charge vos données dans votre propre projet BigQuery, compte Snowflake ou base ClickHouse. Vous gardez vos données, votre data warehouse et votre facture.

Vous fournissez l'endroit où les données arrivent et vous y donnez accès à QUANTI:. QUANTI: crée ensuite un dataset (BigQuery) ou un schéma (Snowflake) par source de données.

<a href="https://docs.quanti.io/store/byod-bigquery" class="button secondary">BigQuery</a> <a href="https://docs.quanti.io/store/byod-snowflake" class="button secondary">Snowflake</a> <a href="https://docs.quanti.io/store/byod-clickhouse" class="button secondary">ClickHouse</a>
{% endcolumn %}
{% endcolumns %}

{% hint style="info" %}
**ClickHouse est réservé à l'offre Enterprise.** Managed BigQuery et votre propre BigQuery sont disponibles sur toutes les offres.
{% endhint %}

## Aller plus loin

<table data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-cover data-type="image">Cover image</th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Savoir ce que QUANTI: peut faire dans votre compte Snowflake</strong></td><td>Ce que le script d'installation accorde, comment partager vos propres tables, comment couper l'accès, et ce que cela coûte.</td><td><a href="../.gitbook/assets/feature_snowflake_security.svg">feature_snowflake_security.svg</a></td><td><a href="https://docs.quanti.io/store/byod-snowflake/byod-snowflake-security">Savoir ce que QUANTI: peut faire dans votre compte Snowflake</a></td></tr><tr><td><strong>Donner à QUANTI: l'accès à votre projet GCP</strong></td><td>Comment donner des droits à un compte de service dans Google Cloud Platform.</td><td><a href="../.gitbook/assets/feature_configure_gcp.svg">feature_configure_gcp.svg</a></td><td><a href="https://docs.quanti.io/store/byod-bigquery/bigquery">Donner à QUANTI: l'accès à votre projet GCP</a></td></tr></tbody></table>

## Documentation

La documentation de référence est pour l'instant en anglais.

<table data-view="cards"><thead><tr><th width="48"></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><img src="../.gitbook/assets/destination-managed-bigquery.svg" alt="" data-size="line"></td><td><strong>Managed BigQuery</strong></td><td>QUANTI: provisionne et gère un data warehouse BigQuery pour vous. Aucune configuration GCP de votre côté.</td><td><a href="https://docs.quanti.io/store/managed-bigquery">Managed BigQuery</a></td></tr><tr><td><img src="../.gitbook/assets/destination-bigquery.svg" alt="" data-size="line"></td><td><strong>BigQuery</strong></td><td>Chargez vos données dans votre propre projet Google BigQuery.</td><td><a href="https://docs.quanti.io/store/byod-bigquery">BigQuery</a></td></tr><tr><td><img src="../.gitbook/assets/destination-snowflake.svg" alt="" data-size="line"></td><td><strong>Snowflake</strong></td><td>Chargez vos données dans votre propre compte Snowflake.</td><td><a href="https://docs.quanti.io/store/byod-snowflake">Snowflake</a></td></tr><tr><td><img src="../.gitbook/assets/destination-clickhouse.svg" alt="" data-size="line"></td><td><strong>ClickHouse</strong></td><td>Chargez vos données dans votre propre base ClickHouse.</td><td><a href="https://docs.quanti.io/store/byod-clickhouse">ClickHouse</a></td></tr></tbody></table>

<a href="https://www.quanti.io/contact" class="button primary">Demander une démo</a>
