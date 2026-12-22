---
description: Modèles d'URL recommandés pour le rapprochement des clics publicitaires entre plateformes
---

# Tracking Templates

## Qu'est-ce qu'un tracking template ?

Un **tracking template** est un paramètre d'URL ajouté à l'URL de destination de vos annonces. Lorsqu'un utilisateur clique sur une annonce, la plateforme publicitaire remplace automatiquement les variables dynamiques du template par les valeurs réelles de ce clic (identifiant de campagne, identifiant de groupe d'annonces, identifiant de création, etc.) et ajoute le résultat à l'URL de la page de destination.

Par exemple, un clic sur une campagne Google Ads peut produire une URL comme celle-ci :

```
https://www.example.com/page?qid=qid_gad_c12345678_g987654_a11223344
```

Ce paramètre `qid` est ensuite lu par tout outil analytics qui collecte des données lors du chargement de cette page.

***

## Pourquoi QUANTI: utilise-t-il des tracking templates ?

QUANTI: relie les données de vos plateformes publicitaires (dépenses, impressions, clics) à vos données de sessions et de conversions sur site. Pour joindre ces deux sources de données, QUANTI: a besoin d'une clé commune : la valeur `qid` portée par l'URL.

Le paramètre `qid` est conçu pour fonctionner avec tout outil de collecte de données analytics connecté à QUANTI:. Il est capté de deux façons selon votre configuration :

* **Tag de suivi QUANTI:** : le tag lit le `qid` directement dans l'URL et le stocke avec la session dans les tables `raw_hits` et `raw_sessions`.
* **Outils analytics tiers** (GA4, Piano Analytics, Piwik PRO et d'autres) : lorsque `qid` figure dans l'URL de la page de destination, ces outils le captent comme un paramètre d'URL dans leurs propres données. QUANTI: peut alors le lire dans les données de votre connecteur analytics et l'utiliser comme clé de rapprochement.

Dans les deux cas, QUANTI: peut rattacher chaque session ou conversion à sa campagne, à son groupe d'annonces et à sa création exacts, sur toutes les plateformes publicitaires, dans un seul modèle de données.

Sans tracking template, l'attribution multiplateforme repose sur les seuls paramètres UTM, qui ne portent pas d'identifiants publicitaires détaillés et ne peuvent pas relier une session à une création ou à un groupe d'annonces précis.

***

## Structure du template

Tous les templates QUANTI: suivent la même convention de nommage :

```
qid_{platform}_c{campaign_id}_g{ad_group_id}_a{ad_id}
```

Où `c`, `g` et `a` signifient respectivement **campaign**, **group** et **ad**. Lorsqu'un champ n'est pas disponible pour une plateforme donnée, la variable est laissée vide.

Le préfixe `{platform}` est un code de 3 lettres qui identifie la source publicitaire, par exemple `gad` pour Google Ads, `fbk` pour Meta, `lkd` pour LinkedIn.

***

## Templates par plateforme

## Affilae

```
qid_aff_c{affiliateTrackingId}_g_a
```

***

## Amazon Ads

```
qid_amz_c[campaign.id]_g[ad_group.id]_a
```

***

## Awin

```
qid_awn_c{publisherId}_g_a
```

***

## Commission Junction

```
qid_cmj_c{pubCid}_g{pid}_a
```

***

## Criteo

```
qid_crt_c{{campaign_id}}_g{{adset_id}}_a
```

***

## DV360

```
qid_dv3_c${CAMPAIGN_ID}_g_a
```

***

## Effinity

```
qid_efi_c{id_programme}_g{id_affilie}_a{id_link}
```

***

## Google Ads

```
qid_gad_c{campaignid}_g{adgroupid}_a{creative}
```

Référence : [paramètres ValueTrack de Google Ads](https://developers.google.com/google-ads/api/docs/reporting/valuetrack-mapping)

***

## LinkedIn Ads

```
qid_lkd_c_CAMPAIGN_GROUP_ID_g_CAMPAIGN_ID_a_CREATIVE_ID
```

***

## Meta Ads

```
qid_fbk_c{{campaign.id}}_g{{adset.id}}_a{{ad.id}}
```

Référence : [paramètres d'URL dynamiques de Meta](https://www.facebook.com/business/help/2360940870872492)

***

## Microsoft Advertising

```
qid_bga_c{CampaignId}_g{AdGroupId}_a{AdId}
```

Référence : [paramètres de suivi d'URL de Microsoft Ads](https://help.ads.microsoft.com/#apex/ads/en/56799/2)

***

## Outbrain

```
qid_otb_c{{campaign_id}}_g{{publisher_id}}_a
```

***

## Pinterest Ads

```
qid_pin_c{campaignid}_g{adgroupid}_a{adid}
```

***

## Rakuten Advertising

```
qid_rak_c_g_a
```

***

## RTB House

```
qid_rtb_c{{subcampaignhash}}_g{{user_segment_id}}_a{{creative_hash}}
```

***

## Snapchat

```
qid_snp_c{{campaign.id}}_g{{adSet.id}}_a{{ad.id}}
```

***

## Stylight

```
qid_stl_c_g_a
```

***

## Taboola

```
qid_tbl_c{campaign_id}_g_a
```

***

## TikTok Ads

```
qid_tik_c__CAMPAIGN_ID__g__AID__a__CID
```

***

## Wonderpush

```
qid_wdp_c{{ campaign.id }}_g_a
```
