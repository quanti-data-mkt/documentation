# FAQ : Google Ads

## Pourquoi les données Auction Insights ne sont-elles pas disponibles ?

Le rapport Auction Insights vous permet de comparer vos performances à celles des autres annonceurs qui participent aux mêmes enchères. Il expose six métriques : Impression Share, Overlap Rate, Position Above Rate, Top of Page Rate, Absolute Top of Page Rate et Outranking Share.

Ces métriques existent dans l'API Google Ads (`metrics.auction_insight_search_*`), mais l'accès est réservé aux comptes explicitement approuvés par Google dans le cadre d'un programme de liste d'autorisation. Ce programme est actuellement fermé : Google n'accepte plus de nouvelles demandes, y compris par l'intermédiaire d'un représentant Google. L'équipe de l'API Google Ads l'a confirmé lors d'échanges publics sur le forum officiel des développeurs (juin 2025).

**Source** : [Google Ads API Forum, Feature Request Auction Insights](https://groups.google.com/g/adwords-api/c/30s21wGZkOU)

### Accéder à ces données en attendant

La seule option disponible est l'interface Google Ads :

1. Connectez-vous à votre compte Google Ads
2. Allez dans **Insights** > **Reports** > **Auction Insights**
3. Sélectionnez la période et le niveau (campagne, groupe d'annonces, mot-clé), puis exportez le rapport manuellement

### Ce que nous faisons

Nous suivons les [notes de version de l'API Google Ads](https://developers.google.com/google-ads/api/docs/release-notes) et le [blog des développeurs Google Ads](https://ads-developers.googleblog.com/search/label/google_ads_api). Dès que Google ouvrira l'accès à ces métriques, nous les intégrerons au connecteur.
