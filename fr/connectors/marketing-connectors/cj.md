---
title: CJ connector
lead: ''
date: 2020-11-16T12:59:39.000Z
lastmod: 2020-11-16T12:59:39.000Z
draft: false
images: []
menu:
  docs:
    parent: prologue
weight: 110
toc: true
description: 'Connectez CJ à QUANTI: en suivant notre guide de configuration'
---

# CJ

<a href="https://dbdiagram.io/e/68270cd31227bdcb4e9e10aa/68270d411227bdcb4e9e225d" class="button primary" data-icon="table-tree">Pre-built reports et définitions  </a>

***

## <mark style="background-color:blue;">Prérequis</mark>

Pour connecter CJ à QUANTI:, vous avez besoin d'un compte [CJ](https://www.cj.com/?utm_source=quanti.io\&utm_medium=partnership).

***

## <mark style="background-color:blue;">Instructions de configuration</mark>

### Trouvez l'identifiant annonceur

1. Connectez-vous à votre [compte CJ](https://signin.cj.com/login).
2.  En haut à droite, vous pouvez cliquer sur un champ de sélection multiple qui vous permet de choisir parmi vos différents comptes. Les identifiants annonceur sont les CID affichés à côté de chaque nom de compte.\
    <br>

    <figure><img src="../../.gitbook/assets/cj1.png" alt="Chemin d'accès pour trouver l'identifiant annonceur" width="302"><figcaption><p>Chemin d'accès pour trouver l'identifiant annonceur</p></figcaption></figure>


3. Notez l'identifiant annonceur. Vous en aurez besoin dans QUANTI: pour la configuration.
4. N.B. : avec le connecteur CJ, vous ne pouvez récupérer les données que d'un seul annonceur. Vous devez créer plusieurs connecteurs si vous avez plusieurs comptes annonceur.

### Trouvez le jeton

1. Pour récupérer le jeton nécessaire, il n'y a pas d'autre moyen que de le demander à votre account manager.
2. Notez le jeton d'API. Vous en aurez besoin dans QUANTI: pour la configuration.

### Dans QUANTI:, terminez la configuration

1. Dans le formulaire de configuration du connecteur, saisissez le nom de votre choix.
2. Saisissez l'identifiant annonceur trouvé à l'étape 1.
3. Saisissez le jeton trouvé à l'étape 2.
4. Cliquez sur Save & Test. QUANTI: prend le relais et synchronise vos données CJ.

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose un pre-built report : une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

### Advertiser Commissions

Commissions annonceur CJ Affiliate : une ligne par commission/action avec les montants financiers (vente, commission, frais CJ), les métadonnées de suivi (dates de clic/d'événement/de comptabilisation, appareil, navigateur), le statut de validation et des attributs propres à chaque verticale. Analyse de la performance d'affiliation par annonceur : suivi du chiffre d'affaires et des commissions, attribution aux éditeurs, suivi des validations/corrections, analyse des codes promo et des appareils.

Table: `partnerships_kpi`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `action_status` | STRING | Statut de la commission : new, extended, locked ou closed. |
| `action_tracker_id` | STRING | Identifiant unique de l'action définie par l'annonceur associée à la commission. |
| `action_tracker_name` | STRING | Nom de l'action (tel que défini par l'annonceur) pour cette commission. |
| `action_type` | STRING | Type d'action de la commission : bonus, click, imp, item_lead, item_sale, perf_inc, sim_lead ou sim_sale. |
| `ad_owner` | STRING | CID de l'annonceur via lequel le lien a été cliqué (ne concerne que les comptes à corrélation croisée). |
| `adv_commission_amount_adv_currency` | STRING | Montant de la commission annonceur dans la devise de l'annonceur (attribut réservé aux annonceurs). |
| `adv_commission_amount_usd` | STRING | Montant de la commission annonceur en USD (attribut réservé aux annonceurs). |
| `advertiser_id` | STRING | CID de l'annonceur pour cette commission. |
| `advertiser_name` | STRING | Nom de l'annonceur pour cette commission. |
| `aid` | STRING | Numéro d'identification de l'annonce. |
| `cj_fee_adv_currency` | STRING | Frais CJ dans la devise de l'annonceur (attribut réservé aux annonceurs). |
| `cj_fee_usd` | STRING | Frais CJ en USD (attribut réservé aux annonceurs). |
| `click_date` | DATETIME | Date du clic pour la commission. |
| `click_referring_url` | STRING | URL référente du clic pour la commission. |
| `commission_id` (clé) | STRING | Numéro d'identification de la commission. |
| `concluding_browser` | STRING | Navigateur dans lequel la transaction a été finalisée. |
| `concluding_device_name` | STRING | Nom de l'appareil sur lequel la transaction a été conclue. |
| `concluding_device_type` | STRING | Type d'appareil sur lequel la transaction a été conclue. |
| `correction_reason` | STRING | S'il ne s'agit pas d'une transaction d'origine, le motif de correction de la transaction. |
| `country` | STRING | Pays où la transaction a eu lieu. |
| `coupon` | STRING | Code de coupon/bon de réduction utilisé dans la transaction. |
| `event_date` | DATETIME | Date de l'événement pour la commission, en UTC. |
| `initiating_browser` | STRING | Navigateur dans lequel la transaction a été initiée. |
| `initiating_device_name` | STRING | Nom de l'appareil sur lequel la transaction a été initiée. |
| `initiating_device_type` | STRING | Type d'appareil sur lequel la transaction a été initiée. |
| `is_cross_device` | STRING | Indique si la transaction a été attribuée grâce au suivi multi-appareils. |
| `locking_date` | DATETIME | Date à laquelle la commission est verrouillée pour prolongation ou correction. |
| `locking_method` | STRING | Méthode de verrouillage de la commission selon les conditions du programme : IMMEDIATE, FIXED_DATE, OPEN_ENDED ou FIXED_DURATION. |
| `new_to_file` | STRING | Indicateur défini par l'annonceur précisant si le client est nouveau ou existant pour l'annonceur (attribut réservé aux annonceurs). |
| `order_discount_adv_currency` | STRING | Remise associée à la commande, dans la devise de l'annonceur. |
| `order_discount_orig_currency` | STRING | Remise associée à la commande, dans la devise d'origine. |
| `order_discount_pub_currency` | STRING | Remise associée à la commande, dans la devise de l'éditeur. |
| `order_discount_usd` | STRING | Remise associée à la commande, en USD. |
| `order_id` | STRING | Numéro d'identification de la commande attribué par l'annonceur. |
| `original` | STRING | True pour une transaction d'origine, false pour une transaction non originale ou corrigée. Les enregistrements d'origine et corrigés sont des écarts : les combiner pour obtenir les montants définitifs. |
| `original_action_id` | STRING | Numéro d'identification servant à rapprocher la transaction d'origine et ses transactions corrigées. |
| `posting_date` | DATETIME | Date de comptabilisation de la commission. |
| `pub_commission_amount_usd` | STRING | Montant de la commission de l'éditeur en USD. |
| `publisher_id` | STRING | CID de l'éditeur pour cette commission. |
| `publisher_name` | STRING | Nom de l'éditeur pour cette commission. |
| `reviewed_status` | STRING | Indique si l'annonceur a examiné la transaction. |
| `sale_amount_adv_currency` | STRING | Montant de la vente dans la devise de l'annonceur. |
| `sale_amount_pub_currency` | STRING | Montant de la vente dans la devise de l'éditeur. |
| `sale_amount_usd` | STRING | Montant de la vente en USD. |
| `site_to_store_offer` | STRING | Code de coupon utilisé ; indique une transaction d'offre site-to-store. |
| `source` | STRING | Source de la transaction. |
| `validation_status` | STRING | Statut de validation de la commande : PENDING, ACCEPTED, DECLINED ou AUTOMATED. |
| `website_id` | STRING | Numéro d'identification du site de l'éditeur. |
| `website_name` | STRING | Nom du site de l'éditeur. |
| `vertical_attributes_ancillary_spend` | STRING | Montant des dépenses annexes de la transaction (attribut réservé aux annonceurs). |
| `vertical_attributes_annual_fee` | STRING | Frais annuels associés à ce produit. |
| `vertical_attributes_application_status` | STRING | Statut de la demande au moment où la transaction a été envoyée à CJ. |
| `vertical_attributes_apr` | STRING | TAEG au moment de l'approbation de la demande. |
| `vertical_attributes_apr_transfer` | STRING | TAEG pour les transferts. |
| `vertical_attributes_apr_transfer_time` | STRING | Durée de la période de transfert au TAEG, en mois. |
| `vertical_attributes_booking_date` | DATETIME | Date de la réservation (YYYY-MM-DD). |
| `vertical_attributes_booking_status` | STRING | Statut de la réservation (par ex. confirmed, pending). |
| `vertical_attributes_booking_value_post_tax` | STRING | Valeur de la réservation après taxes. |
| `vertical_attributes_booking_value_pre_tax` | STRING | Valeur de la réservation avant taxes. |
| `vertical_attributes_brand` | STRING | Marque du ou des articles achetés. |
| `vertical_attributes_brand_id` | STRING | Identifiant de la marque de l'article réservé. |
| `vertical_attributes_business_unit` | STRING | Business unit via laquelle le client a acheté. |
| `vertical_attributes_campaign_id` | STRING | ID de la campagne marketing propre à l'annonceur. |
| `vertical_attributes_campaign_name` | STRING | Nom de la campagne marketing propre à l'annonceur. |
| `vertical_attributes_card_category` | STRING | Nom de la catégorie de carte. |
| `vertical_attributes_car_options` | STRING | Indique si d'autres options de location de voiture ont été choisies (par exemple une assurance). |
| `vertical_attributes_cash_advance_fee` | STRING | Frais d'avance de trésorerie associés à ce produit. |
| `vertical_attributes_category` | STRING | Catégorie de l'article (par ex. cashback pour une carte de crédit personnelle avec remboursement). |
| `vertical_attributes_city` | STRING | Nom de la ville du lieu (par ex. pour un hôtel ou un événement). |
| `vertical_attributes_class` | STRING | Catégorie de classe de l'article réservé ou acheté. |
| `vertical_attributes_confirmation_number` | STRING | Numéro de confirmation du prestataire (par ex. numéro de confirmation d'un vol par une compagnie aérienne). |
| `vertical_attributes_contract_length` | STRING | Durée du contrat, en mois. |
| `vertical_attributes_contract_type` | STRING | Description du contrat propre à l'annonceur. |
| `vertical_attributes_country_code` | STRING | Pays où la transaction a eu lieu. |
| `vertical_attributes_coupon_discount` | STRING | Montant de la remise appliquée par le coupon utilisé. |
| `vertical_attributes_coupon_type` | STRING | Type de coupon. |
| `vertical_attributes_credit_line` | STRING | Montant du crédit accordé. |
| `vertical_attributes_credit_quality` | STRING | Qualité du crédit du client : 300-579 très faible, 580-669 passable, 670-739 bonne, 740-799 très bonne, 800-850 exceptionnelle. |
| `vertical_attributes_credit_report` | STRING | Indique si le client a reçu, acheté ou obtenu gratuitement un rapport de solvabilité, ou commencé un essai d'un service de rapports. |
| `vertical_attributes_cruise_type` | STRING | Type de croisière (par exemple Alaska, Caraïbes). |
| `vertical_attributes_cust_country` | STRING | Pays du client acheteur, code ISO 3166-1 alpha-2 (ex. US, FR). |
| `vertical_attributes_customer_location` | STRING | Pays du client acheteur, code ISO 3166-1 alpha-3. |
| `vertical_attributes_cust_segment` | STRING | Segment client propre à l'annonceur. |
| `vertical_attributes_cust_status` | STRING | Indique si le client est nouveau ou existant. |
| `vertical_attributes_cust_type` | STRING | Type de client (ex. entreprise, particulier, professionnel, loisirs). |
| `vertical_attributes_delivery` | STRING | Mode de livraison. |
| `vertical_attributes_description` | STRING | Description du produit ou de la fiche. |
| `vertical_attributes_dest_city` | STRING | Nom de la ville de destination du service (par ex. New York). |
| `vertical_attributes_dest_country` | STRING | Pays de destination du service, code ISO 3166-1 alpha-2. |
| `vertical_attributes_destination_id` | STRING | ID de destination du service, généralement un code défini par l'annonceur pour une ville ou un État/une province de destination. |
| `vertical_attributes_dest_state` | STRING | Code de l'État/la province de destination du service, selon ISO 3166. |
| `vertical_attributes_domestic` | STRING | Indique si le client réside aux États-Unis (yes/no). |
| `vertical_attributes_dropoff_iata` | STRING | Code IATA du lieu de restitution lorsqu'il s'agit d'un aéroport. |
| `vertical_attributes_dropoff_id` | STRING | ID unique de l'agence de location de voitures du lieu de restitution. |
| `vertical_attributes_duration` | STRING | Durée en jours (ex. nombre de nuits d'un séjour à l'hôtel, durée d'un essai). |
| `vertical_attributes_end_date_time` | STRING | Date/heure de départ. |
| `vertical_attributes_flight_fare_type` | STRING | Type de tarif aérien. |
| `vertical_attributes_flight_options` | STRING | Indique si d'autres options de vol ont été choisies (par exemple le wifi). |
| `vertical_attributes_flight_type` | STRING | Type de vol (par exemple direct, avec escale, de nuit). |
| `vertical_attributes_flyer_miles` | STRING | Indique si des miles ont été gagnés sur ce vol. |
| `vertical_attributes_funded_amount` | STRING | Montant de l'approvisionnement du compte. |
| `vertical_attributes_funded_currency` | STRING | Devise de l'alimentation initiale du compte. |
| `vertical_attributes_genre` | STRING | Catégorie ou genre de divertissement (livres, films, streaming, musique…) ; au niveau de la transaction uniquement. |
| `vertical_attributes_guests` | STRING | Nombre de voyageurs. |
| `vertical_attributes_iata` | STRING | Code IATA de chaque ville d'un programme de vols (liste séparée par des virgules). |
| `vertical_attributes_introductory_apr` | STRING | TAEG promotionnel sur les achats. |
| `vertical_attributes_introductory_apr_time` | STRING | Durée du TAEG promotionnel, en mois. |
| `vertical_attributes_item_id` | STRING | ID du ou des articles achetés ; liste séparée par des virgules s'il y en a plusieurs. |
| `vertical_attributes_item_name` | STRING | Nom de l'article acheté. |
| `vertical_attributes_item_type` | STRING | Type d'article (par exemple personal pour une carte de crédit personnelle avec cashback). |
| `vertical_attributes_itinerary_id` | STRING | ID de l'itinéraire de réservation. |
| `vertical_attributes_lifestage` | STRING | Profil démographique général (par ex. personne venant de déménager, étudiant, petite entreprise) indiquant comment et pourquoi une carte sera utilisée. |
| `vertical_attributes_location` | STRING | ID ou nom, propre à l'annonceur, du magasin ou du lieu que le client va visiter ou a visité. |
| `vertical_attributes_loyalty_earned` | STRING | Indique si des points de fidélité ont été gagnés. |
| `vertical_attributes_loyalty_first_time_signup` | STRING | Indique si cette commande a conduit le consommateur à rejoindre le programme de fidélité. |
| `vertical_attributes_loyalty_level` | STRING | Niveau du statut de fidélité du client. |
| `vertical_attributes_loyalty_redeemed` | STRING | Indique si des points de fidélité ont été utilisés. |
| `vertical_attributes_loyalty_status` | STRING | Statut d'adhésion du client. |
| `vertical_attributes_margin` | STRING | Marge bénéficiaire de la transaction (attribut réservé à l'annonceur). |
| `vertical_attributes_marketing_channel` | STRING |  |
| `vertical_attributes_min_balance` | STRING | Solde de trésorerie minimal requis pour le compte. |
| `vertical_attributes_min_deposit` | STRING | Montant minimal du dépôt. |
| `vertical_attributes_min_stay_duration` | STRING | Durée de séjour minimale requise, en jours. |
| `vertical_attributes_no_cancellation` | STRING | Indique si une politique de non-annulation s'appliquait à la transaction (yes/no). |
| `vertical_attributes_or_city` | STRING | Nom de la ville d'origine du service (par ex. New York). |
| `vertical_attributes_or_country` | STRING | Pays d'origine du service, code ISO 3166-1 alpha-2. |
| `vertical_attributes_or_state` | STRING | Code de l'État/la province d'origine du service, selon ISO 3166. |
| `vertical_attributes_paid_at_booking_post_tax` | STRING | Montant payé à la réservation, après taxes. |
| `vertical_attributes_paid_at_booking_pre_tax` | STRING | Montant payé à la réservation, avant taxes. |
| `vertical_attributes_payment_method` | STRING | Moyen de paiement utilisé (par ex. carte bancaire, PayPal, virement). |
| `vertical_attributes_payment_model` | STRING | Modèle de paiement propre à l'annonceur. |
| `vertical_attributes_pickup_iata` | STRING | Code IATA du lieu de prise en charge lorsqu'il s'agit d'un aéroport. |
| `vertical_attributes_pickup_id` | STRING | ID unique de l'agence de location de voitures du lieu de prise en charge. |
| `vertical_attributes_platform_id` | STRING | Plateforme de l'appareil utilisée par le client (ex. mobile, tablette). |
| `vertical_attributes_point_of_sale` | STRING | Point de vente du client. |
| `vertical_attributes_port` | STRING | Ville du port de départ (ex. pour les croisières). |
| `vertical_attributes_preorder` | STRING | Indique si l'achat a été effectué avant que l'article soit en vente. |
| `vertical_attributes_prepaid` | STRING | Indique si le client a prépayé la transaction (yes/no). |
| `vertical_attributes_prequalify` | STRING | Indique si le demandeur a été pré-qualifié pour la carte. |
| `vertical_attributes_promotion` | STRING | Promotion appliquée (par ex. soldes d'été). |
| `vertical_attributes_promotion_amount` | STRING | Valeur numérique associée à la promotion (par ex. 500 pour une promotion de remboursement de 500 $). |
| `vertical_attributes_promotion_condition_type` | STRING | Type de condition promotionnelle. |
| `vertical_attributes_promotion_ends` | STRING | Heure de fin de la promotion (ISO 8601). |
| `vertical_attributes_promotion_starts` | STRING | Heure de début de la promotion (ISO 8601). |
| `vertical_attributes_promotion_type` | STRING | Type de promotion. |
| `vertical_attributes_quantity` | STRING | Quantité pour un SKU donné, actions simples uniquement. |
| `vertical_attributes_rating` | STRING | Classement en étoiles de l'élément réservé ou acheté. |
| `vertical_attributes_rooms` | STRING | Nombre de chambres réservées. |
| `vertical_attributes_room_type` | STRING | Type de chambre réservée (par ex. hôtel ou croisière). |
| `vertical_attributes_service_type` | STRING | Type de service financier souscrit ou acheté par le client. |
| `vertical_attributes_ship_name` | STRING | Nom du navire de croisière. |
| `vertical_attributes_start_date_time` | STRING | Date/heure d'enregistrement ou d'arrivée. |
| `vertical_attributes_state` | STRING | Code de l'État/la province du magasin ou de l'emplacement, selon ISO 3166-2 (par ex. US-AK). |
| `vertical_attributes_subscription_fee` | STRING | Frais d'abonnement facturés lors de l'inscription à un essai gratuit. |
| `vertical_attributes_subscription_length` | STRING | Durée du produit (par ex. illimitée, 1, 3 ou 6 mois). |
| `vertical_attributes_tax_amount` | STRING | Montant de la taxe. |
| `vertical_attributes_tax_type` | STRING | Type de la taxe. |
| `vertical_attributes_transfer_fee` | STRING | Montant des frais de transfert (par exemple pour une carte de crédit). |
| `vertical_attributes_travel_type` | STRING | Type de voyage réservé (avion, voiture, activités, croisière, événements, hôtel, forfait, restaurants, guides de voyage, location de vacances, autre). |
| `vertical_attributes_trip_type` | STRING | Type de trajet réservé (par exemple aller simple, aller-retour, multi-destinations, aller-retour + hôtel). |
| `vertical_attributes_upsell` | STRING | Indique si le client est passé d'un essai à un abonnement. |

</details>

<!-- End of the pre-built reports -->
