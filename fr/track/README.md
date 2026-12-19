---
description: "Collectez les événements de vos sites et apps avec un serveur Google Tag Manager server-side sur votre propre domaine, ou avec des tags de suivi qui écrivent directement dans votre data warehouse."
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

# Track : tracking server-side et tags de suivi

<div align="left"><figure><img src="../.gitbook/assets/product-track.svg" alt="Track" width="48"><figcaption></figcaption></figure></div>

Track collecte les événements de vos sites web et de vos apps. Il vous donne deux façons de le faire, que vous pouvez combiner : un serveur de tagging server-side qui vous appartient, et des tags de suivi qui envoient les événements directement dans votre data warehouse.

<figure><picture><source srcset="../.gitbook/assets/track-overview_dark.svg" media="(prefers-color-scheme: dark)"><img src="../.gitbook/assets/track-overview.svg" alt="Votre site envoie ses événements à votre propre serveur de tagging, qui les transmet à GA4 et à vos autres destinations. Les tags de suivi écrivent les événements directement dans votre data warehouse. Enrichment permet à vos tags de lire votre data warehouse."></picture><figcaption></figcaption></figure>

## Deux façons de collecter

{% columns %}
{% column width="50%" %}
### Tagging server-side

Un serveur de tagging sur votre propre domaine, par exemple `tag.votresite.com`. Il fait tourner le conteneur **serveur** officiel de Google Tag Manager et transmet les données à GA4 et à vos autres destinations.

Nous hébergeons et opérons le serveur. Le compte Tag Manager, les tags et les décisions restent les vôtres.

<a href="https://docs.quanti.io/track/server-side-tagging" class="button secondary">Tagging server-side</a>
{% endcolumn %}

{% column width="50%" %}
### Tags de suivi

Un tag JavaScript qui capte les événements web et app et les envoie en continu dans votre data warehouse.

Vous obtenez trois tables : chaque hit, chaque session, et chaque conversion attribuée aux sessions qui y ont mené.

<a href="https://docs.quanti.io/track/tag-tracker" class="button secondary">Tags de suivi</a>
{% endcolumn %}
{% endcolumns %}

## Cas d'usage : ce que vous pouvez faire avec Track

Des problèmes concrets, résolus pas à pas.

<table data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-cover data-type="image">Cover image</th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Enchérir sur la marge dans Google Ads</strong></td><td>Envoyez la marge de chaque commande comme valeur de conversion, sans publier vos marges dans la page.</td><td><a href="../.gitbook/assets/usecase_margin_google_ads.svg">usecase_margin_google_ads.svg</a></td><td><a href="use-cases/bid-on-margin-google-ads.md">Enchérir sur la marge dans Google Ads</a></td></tr><tr><td><strong>Tous les cas d'usage</strong></td><td>Tous les cas d'usage Track, au même endroit.</td><td><a href="../.gitbook/assets/usecase_all_track.svg">usecase_all_track.svg</a></td><td><a href="use-cases/README.md">Tous les cas d'usage</a></td></tr></tbody></table>

## Ce que change le tagging server-side

{% columns %}
{% column width="50%" %}
<i class="fa-house-signal">:house-signal:</i> **La mesure passe en first-party.**

Les requêtes partent vers un sous-domaine de votre propre domaine, via des enregistrements DNS que vous contrôlez.

<i class="fa-filter-circle-xmark">:filter-circle-xmark:</i> **Moins de requêtes sont bloquées.**

Les chemins et l'identifiant du conteneur sont propres à votre serveur : les listes de filtrage publiées ne les reconnaissent pas.
{% endcolumn %}

{% column width="50%" %}
<i class="fa-feather">:feather:</i> **Vos pages s'allègent.**

Les scripts des fournisseurs que vous faites passer par le serveur sont servis depuis votre domaine.

<i class="fa-eye">:eye:</i> **Vous voyez ce qui sort.**

Tout passe par votre conteneur : vous décidez de ce que reçoit chaque destination.
{% endcolumn %}
{% endcolumns %}

{% hint style="info" %}
**Ce n'est pas une immunité contre les bloqueurs.** Une part des requêtes reste blocable sur ses seuls paramètres, que nous ne modifions volontairement pas. Nous vérifions nos chemins sur les vraies listes de filtrage au lieu de le supposer.
{% endhint %}

## Aller plus loin

<table data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-cover data-type="image">Cover image</th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Ajoutez les données de votre data warehouse à vos événements</strong></td><td>Avec Enrichment, vos tags lisent des données de votre data warehouse pendant le traitement d'un hit : la marge et le stock d'un produit, le segment d'un client, tout champ que votre site ne connaît pas ou ne doit pas exposer.</td><td><a href="../.gitbook/assets/feature_enrichment.svg">feature_enrichment.svg</a></td><td><a href="https://docs.quanti.io/track/server-side-tagging/enrichment">Ajoutez les données de votre data warehouse à vos événements</a></td></tr><tr><td><strong>Reliez chaque visite à l'annonce qui l'a générée</strong></td><td>Les Tracking Templates ajoutent un identifiant de clic à vos URL d'annonces, pour rattacher chaque visite à son annonce.</td><td><a href="../.gitbook/assets/feature_tracking_templates.svg">feature_tracking_templates.svg</a></td><td><a href="https://docs.quanti.io/track/tracking-templates">Reliez chaque visite à l'annonce qui l'a générée</a></td></tr></tbody></table>

## Documentation

La documentation de référence est pour l'instant en anglais.

<table data-view="cards"><thead><tr><th width="48"></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><i class="fa-server"></i></td><td><strong>Tagging server-side</strong></td><td>Un serveur de tagging à vous, sur votre propre domaine.</td><td><a href="https://docs.quanti.io/track/server-side-tagging">Tagging server-side</a></td></tr><tr><td><i class="fa-code"></i></td><td><strong>Tags de suivi</strong></td><td>Suivez les événements web et app directement dans votre data warehouse.</td><td><a href="https://docs.quanti.io/track/tag-tracker">Tags de suivi</a></td></tr><tr><td><i class="fa-link"></i></td><td><strong>Tracking Templates</strong></td><td>Ajoutez un identifiant de clic à vos URL d'annonces pour relier chaque visite à l'annonce qui l'a générée.</td><td><a href="https://docs.quanti.io/track/tracking-templates">Tracking Templates</a></td></tr></tbody></table>

<a href="https://www.quanti.io/contact" class="button primary">Demander une démo</a>
