---
description: "Renvoyez audiences, conversions et événements de votre data warehouse vers Google Ads, Meta, Google Analytics 4 et Adobe Analytics avec les connecteurs reverse QUANTI:."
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

# Activate : le reverse ETL de votre data warehouse vers vos plateformes publicitaires

<div align="left"><figure><img src="../.gitbook/assets/product-activate.svg" alt="Activate" width="48"><figcaption></figcaption></figure></div>

Activate renvoie les données de votre data warehouse vers les plateformes où vous les exploitez : audiences et conversions vers Google Ads et Meta, événements vers Google Analytics 4, classifications et données offline vers Adobe Analytics.

<figure><picture><source srcset="../.gitbook/assets/activate-overview_dark.svg" media="(prefers-color-scheme: dark)"><img src="../.gitbook/assets/activate-overview.svg" alt="Un connecteur reverse lit une table ou une vue de votre data warehouse et l'envoie à Google Ads, Meta, Google Analytics 4 ou Adobe Analytics, selon un planning ou à la demande."></picture><figcaption></figcaption></figure>

## Comment fonctionne un push

Un connecteur reverse propose un ou plusieurs envois, appelés push. Chaque push a trois éléments, et s'exécute selon le planning Auto-sync ou à la demande avec Sync now.

{% columns %}
{% column width="33%" %}
<i class="fa-table">:table:</i> **Une source**

Une table ou une vue de votre data warehouse.
{% endcolumn %}

{% column width="33%" %}
<i class="fa-right-left">:right-left:</i> **Un mapping**

Quelle colonne de la source remplit quel champ de la destination : email, téléphone, valeur de conversion.
{% endcolumn %}

{% column width="33%" %}
<i class="fa-rotate">:rotate:</i> **Un mode de synchronisation**

Fixé par le push lui-même et affiché sur sa carte. Il décide de ce que chaque synchronisation envoie.
{% endcolumn %}
{% endcolumns %}

## Deux familles de push

{% columns %}
{% column width="50%" %}
### Garder une destination à jour

Le push crée un objet chez le fournisseur et le maintient aligné sur votre source : une liste Customer Match dans Google Ads, une Custom Audience dans Meta.

QUANTI: garde un instantané de ce qu'il a envoyé, et chaque synchronisation n'envoie que les différences. Modes : Mirror, Add only, Remove only.
{% endcolumn %}

{% column width="50%" %}
### Envoyer des événements

Le push alimente un objet que vous possédez déjà : une action de conversion dans Google Ads, un Pixel Meta, une data source Adobe.

Rien n'est créé et rien n'est supprimé chez le fournisseur. Mode : Insert.
{% endcolumn %}
{% endcolumns %}

<a href="https://docs.quanti.io/activate/reverse-connectors" class="button secondary">Le fonctionnement des connecteurs reverse</a>

## Ce que vous pouvez en faire

<table data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-cover data-type="image">Cover image</th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Envoyer vos conversions hors ligne à Google Ads</strong></td><td>Importez vos conversions de clics hors ligne avec le chiffre d'affaires, ou avec la marge pour optimiser sur la rentabilité, afin d'alimenter le Smart Bidding.</td><td><a href="../.gitbook/assets/guide_google_ads_conversions.svg">guide_google_ads_conversions.svg</a></td><td><a href="https://docs.quanti.io/activate/reverse-connectors/google-ads-reverse-connector">Envoyer vos conversions hors ligne à Google Ads</a></td></tr><tr><td><strong>Construire des audiences Meta à partir de vos clients</strong></td><td>Créez et mettez à jour des Custom Audiences pour le reciblage, l'exclusion, ou comme base d'audiences similaires.</td><td><a href="../.gitbook/assets/guide_meta_audiences.svg">guide_meta_audiences.svg</a></td><td><a href="https://docs.quanti.io/activate/reverse-connectors/meta-custom-audiences">Construire des audiences Meta à partir de vos clients</a></td></tr><tr><td><strong>Envoyer des événements server-side à Meta</strong></td><td>Envoyez vos événements à vos Pixels Meta par l'API Conversions, quand les événements du Pixel navigateur sont bloqués.</td><td><a href="../.gitbook/assets/guide_meta_capi.svg">guide_meta_capi.svg</a></td><td><a href="https://docs.quanti.io/activate/reverse-connectors/meta-conversions-api-reverse">Envoyer des événements server-side à Meta</a></td></tr></tbody></table>

## Aller plus loin

<table data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-cover data-type="image">Cover image</th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Reconstruire une destination presque vide</strong></td><td>Un Full resync envoie une fois toutes les lignes de la source, au lieu des seuls changements depuis la dernière synchronisation.</td><td><a href="../.gitbook/assets/feature_full_resync.svg">feature_full_resync.svg</a></td><td><a href="https://docs.quanti.io/activate/reverse-connectors">Reconstruire une destination presque vide</a></td></tr><tr><td><strong>Choisir l'heure de votre synchronisation</strong></td><td>Lancez un push après la fin du chargement des tables qu'il lit : une source lue en plein rafraîchissement ne renvoie aucune ligne, et l'exécution se termine quand même en vert.</td><td><a href="../.gitbook/assets/feature_sync_schedule.svg">feature_sync_schedule.svg</a></td><td><a href="https://docs.quanti.io/get-started/concepts/data-refresh">Choisir l'heure de votre synchronisation</a></td></tr></tbody></table>

## Documentation

La documentation de référence est pour l'instant en anglais.

<table data-view="cards"><thead><tr><th width="48"></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><i class="fa-arrows-rotate"></i></td><td><strong>Connecteurs reverse</strong></td><td>Comment fonctionnent les synchronisations reverse, et ce que chacune envoie.</td><td><a href="https://docs.quanti.io/activate/reverse-connectors">Connecteurs reverse</a></td></tr><tr><td><img src="https://api-connectors-v2.app.quanti.io/v1/connectors/adobeanalytics/logo" alt="" data-size="line"></td><td><strong>Adobe Analytics</strong></td><td>Envoyez classifications et données offline.</td><td><a href="https://docs.quanti.io/activate/reverse-connectors/adobe-analytics-reverse">Adobe Analytics</a></td></tr><tr><td><img src="https://api-connectors-v2.app.quanti.io/v1/connectors/googleads/logo" alt="" data-size="line"></td><td><strong>Google Ads</strong></td><td>Envoyez conversions hors ligne et audiences.</td><td><a href="https://docs.quanti.io/activate/reverse-connectors/google-ads-reverse-connector">Google Ads</a></td></tr><tr><td><img src="https://api-connectors-v2.app.quanti.io/v1/connectors/ga4/logo" alt="" data-size="line"></td><td><strong>Google Analytics 4</strong></td><td>Envoyez les événements côté serveur que la balise Google ne voit pas.</td><td><a href="https://docs.quanti.io/activate/reverse-connectors/google-analytics-4-reverse">Google Analytics 4</a></td></tr><tr><td><img src="https://api-connectors-v2.app.quanti.io/v1/connectors/meta/logo" alt="" data-size="line"></td><td><strong>Meta Conversions API</strong></td><td>Envoyez des événements server-side à vos Pixels Meta.</td><td><a href="https://docs.quanti.io/activate/reverse-connectors/meta-conversions-api-reverse">Meta Conversions API</a></td></tr><tr><td><img src="https://api-connectors-v2.app.quanti.io/v1/connectors/meta/logo" alt="" data-size="line"></td><td><strong>Meta Custom Audiences</strong></td><td>Créez et mettez à jour des audiences pour le reciblage et les audiences similaires.</td><td><a href="https://docs.quanti.io/activate/reverse-connectors/meta-custom-audiences">Meta Custom Audiences</a></td></tr></tbody></table>

<a href="https://www.quanti.io/contact" class="button primary">Demander une démo</a>
