---
description: 'Connectez Stripe à QUANTI: en suivant notre guide de configuration.'
---

# Stripe

<a href="https://dbdiagram.io/e/698c5794bd82f5fce25fed7f/698c5875bd82f5fce26009fe" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Prérequis

Avant de connecter Stripe à QUANTI:, assurez-vous de disposer des éléments suivants :

* **Compte Stripe** : un compte Stripe actif (Standard ou Express)
* **Accès à l'API** : un accès administrateur à votre Stripe Dashboard
* **Clés API** : la possibilité de générer des clés API restreintes avec des autorisations de lecture
* **Live mode** : pour les données de production, assurez-vous d'utiliser des clés API en live mode (le test mode est aussi pris en charge pour le développement)

***

## Instructions de configuration

{% stepper %}
{% step %}
#### Générez une clé API Stripe

* Connectez-vous à votre [Stripe Dashboard](https://dashboard.stripe.com/)
* Accédez à **Developers** > **API keys**
* Cliquez sur **Create restricted key**
* Stripe vous demande comment vous utiliserez la clé : choisissez **Send this key to a third-party application**. QUANTI: est ce tiers
* Stripe demande ensuite le **name** et l'**URL** de ce tiers : saisissez `QUANTI Integration` et `https://app.quanti.io`. Ce sont deux libellés : Stripe les conserve à côté de la clé dans votre liste de clés API pour que vous puissiez savoir plus tard qui détient quelle clé. Aucun des deux ne restreint les endroits où la clé peut être utilisée
* Cochez **Customise permissions for this key**, puis configurez les autorisations de lecture suivantes :
  * Account : Read (**obligatoire**). QUANTI: appelle `/v1/account` pour vérifier la clé et identifier votre compte. Sans cette autorisation, Stripe renvoie un 403 et la clé est rejetée comme invalide
  * Customers : Read
  * Payment Intents : Read
  * Refunds : Read
  * Disputes : Read
  * Setup Intents : Read
  * Products : Read
  * Prices : Read
  * Shipping Rates : Read
  * Subscriptions : Read
  * Subscription Items : Read
  * Usage Records : Read (nécessaire au rapport **usage_record_summaries**)
  * Orders : Read (nécessaire au rapport **order_returns**)
* Ces deux rapports sont sélectionnés par défaut. Si vous omettez l'une de ces deux autorisations, désélectionnez le rapport correspondant à l'étape suivante, sinon il échoue avec un 403 à chaque synchronisation
* Laissez toutes les autres autorisations sur **None**
* Copiez la clé API générée et conservez-la en lieu sûr
{% endstep %}

{% step %}
#### Dans QUANTI:, établissez la connexion

* Dans QUANTI:, accédez à **Connectors**
* Sélectionnez **Stripe** parmi les connecteurs disponibles
* Collez votre clé API Stripe dans le champ d'authentification
* Choisissez votre environnement :
  * **Live mode** : pour les données de production
  * **Test mode** : pour le développement et les tests
* Cliquez sur **Verify Connection**
{% endstep %}

{% step %}
#### Sélectionnez les pre-built reports

* Passez en revue les pre-built reports disponibles (voir la section ci-dessous pour plus de détails)
* Toutes les tables sont sélectionnées par défaut, vous pouvez désélectionner celles dont vous n'avez pas besoin
* Tables recommandées pour la plupart des cas d'usage :
  * **Customers** : données de référence des clients
  * **Payment Intents** : toutes les transactions de paiement
  * **Subscriptions** : suivi des revenus récurrents
  * **Refunds** : analyse des remboursements
* Cliquez sur **Next**
{% endstep %}

{% step %}
#### Terminez la configuration

* Définissez une fréquence de synchronisation et une fenêtre de rattrapage (lookback window)
* Cliquez sur **Save**
* Pour la première synchronisation, vous disposez des options suivantes :
  * Activez la synchronisation automatique pour des synchronisations récurrentes selon vos paramètres, en cliquant sur le bouton à bascule
  * Lancez une récupération de l'historique en choisissant les dates souhaitées dans l'onglet des données historiques
  * Lancez immédiatement une synchronisation manuelle en cliquant sur le bouton **Sync now**
* Attendez la fin de la synchronisation. Rendez-vous ensuite dans votre data warehouse pour vérifier que les tables sont alimentées
* Consultez le tableau de bord du connecteur pour connaître le statut de la synchronisation et les éventuelles erreurs
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 15 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

## Tables de dimensions

### Customers

Clients Stripe avec leurs informations de facturation, de livraison et de remise.

Table: `customers`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant unique du client |
| `name` | STRING | Nom du client |
| `email` | STRING | E-mail du client |
| `phone` | STRING | Numéro de téléphone |
| `currency` | STRING | Devise par défaut |
| `description` | STRING | Description |
| `delinquent` | BOOLEAN | Le client a un paiement en retard |
| `livemode` | BOOLEAN | Mode live ou mode test |
| `created` | TIMESTAMP | Date de création |
| `address_city` | STRING | Ville |
| `address_country` | STRING | Pays (code ISO) |
| `address_line1` | STRING | Adresse, ligne 1 |
| `address_line2` | STRING | Adresse, ligne 2 |
| `address_postal_code` | STRING | Code postal |
| `address_state` | STRING | État ou région |
| `default_source` | STRING | ID de la source de paiement par défaut |
| `invoice_prefix` | STRING | Préfixe du numéro de facture |
| `invoice_settings_default_payment_method` | STRING | Moyen de paiement par défaut des factures |
| `invoice_settings_footer` | STRING | Pied de page de la facture |
| `next_invoice_sequence` | INTEGER | Prochain numéro de séquence de facture |
| `preferred_locales` | STRING | Locales préférées (JSON) |
| `shipping_name` | STRING | Nom du destinataire de la livraison |
| `shipping_phone` | STRING | Numéro de téléphone de livraison |
| `shipping_address_city` | STRING | Ville de livraison |
| `shipping_address_country` | STRING | Pays de livraison |
| `shipping_address_line1` | STRING | Ligne 1 de l'adresse de livraison |
| `shipping_address_line2` | STRING | Ligne 2 de l'adresse de livraison |
| `shipping_address_postal_code` | STRING | Code postal de livraison |
| `shipping_address_state` | STRING | État ou région de livraison |
| `tax_exempt` | STRING | Statut d'exonération fiscale |
| `test_clock` | STRING | ID de l'horloge de test |
| `discount_id` | STRING | ID de la remise |
| `discount_coupon_id` | STRING | ID du coupon |
| `discount_start` | TIMESTAMP | Début de la remise |
| `discount_end` | TIMESTAMP | Fin de la remise |
| `discount_promotion_code` | STRING | Code promo appliqué |
| `metadata` | STRING | Métadonnées |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `balance` | INTEGER | Solde actuel en centimes |
| `discount_coupon_percent_off` | FLOAT | Pourcentage de remise |
| `discount_coupon_amount_off` | INTEGER | Montant de la remise en centimes |

</details>

### Prices

Prix des produits (remplace SKU).

Table: `prices`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant unique |
| `product` | STRING | ID du produit lié |
| `unit_amount_decimal` | STRING | Montant unitaire décimal |
| `currency` | STRING | Devise |
| `active` | BOOLEAN | Actif |
| `type` | STRING | Type (one_time, recurring) |
| `billing_scheme` | STRING | Schéma de facturation (per_unit, tiered) |
| `lookup_key` | STRING | Clé de recherche |
| `nickname` | STRING | Surnom interne |
| `recurring_interval` | STRING | Intervalle de récurrence |
| `recurring_interval_count` | INTEGER | Nombre d'intervalles |
| `recurring_usage_type` | STRING | Type d'usage (licensed, metered) |
| `recurring_meter` | STRING | ID du compteur de consommation |
| `tax_behavior` | STRING | Comportement fiscal |
| `tiers_mode` | STRING | Mode des paliers de prix |
| `transform_quantity_divide_by` | INTEGER | Diviseur de quantité |
| `transform_quantity_round` | STRING | Mode d'arrondi |
| `livemode` | BOOLEAN | Mode live |
| `created` | TIMESTAMP | Date de création |
| `metadata` | STRING | Métadonnées |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `unit_amount` | INTEGER | Montant unitaire en centimes |

</details>

### Products

Catalogue de produits Stripe.

Table: `products`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant unique |
| `name` | STRING | Nom du produit |
| `description` | STRING | Description |
| `active` | BOOLEAN | Actif |
| `type` | STRING | Type (good, service) |
| `default_price` | STRING | ID du prix par défaut |
| `images` | STRING | URL des images (JSON) |
| `marketing_features` | STRING | Fonctionnalités marketing (JSON) |
| `package_dimensions_height` | FLOAT | Hauteur du colis (pouces) |
| `package_dimensions_length` | FLOAT | Longueur du colis (pouces) |
| `package_dimensions_weight` | FLOAT | Poids du colis (onces) |
| `package_dimensions_width` | FLOAT | Largeur du colis (pouces) |
| `shippable` | BOOLEAN | Bien physique expédiable |
| `statement_descriptor` | STRING | Libellé de relevé bancaire |
| `tax_code` | STRING | Code fiscal |
| `unit_label` | STRING | Libellé de l'unité |
| `url` | STRING | URL publique du produit |
| `livemode` | BOOLEAN | Mode live |
| `created` | TIMESTAMP | Date de création |
| `updated` | TIMESTAMP | Date de mise à jour |
| `metadata` | STRING | Métadonnées |

</details>

### Shipping Rates

Tarifs de livraison configurés sur le compte.

Table: `shipping_rates`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant unique |
| `display_name` | STRING | Nom d'affichage |
| `active` | BOOLEAN | Actif |
| `type` | STRING | Type de calcul |
| `fixed_amount_currency` | STRING | Devise |
| `delivery_estimate_minimum_unit` | STRING | Unité de l'estimation de livraison minimale |
| `delivery_estimate_minimum_value` | INTEGER | Valeur de l'estimation de livraison minimale |
| `delivery_estimate_maximum_unit` | STRING | Unité de l'estimation de livraison maximale |
| `delivery_estimate_maximum_value` | INTEGER | Valeur de l'estimation de livraison maximale |
| `tax_behavior` | STRING | Comportement fiscal |
| `tax_code` | STRING | Code fiscal |
| `livemode` | BOOLEAN | Mode live |
| `created` | TIMESTAMP | Date de création |
| `metadata` | STRING | Métadonnées |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `fixed_amount_amount` | INTEGER | Montant en centimes |

</details>

### Subscription Items

Articles individuels composant chaque abonnement.

Table: `subscription_items`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant unique |
| `subscription` | STRING | ID de l'abonnement parent |
| `price_id` | STRING | ID du prix |
| `price_product` | STRING | ID du produit |
| `price_active` | BOOLEAN | Indique si le prix est actif |
| `price_currency` | STRING | Devise du prix |
| `price_type` | STRING | Type de prix |
| `price_recurring_interval` | STRING | Intervalle de récurrence |
| `price_recurring_interval_count` | INTEGER | Nombre d'intervalles |
| `price_recurring_usage_type` | STRING | Type d'usage |
| `billing_thresholds_usage_gte` | INTEGER | Seuil de consommation déclenchant une facture |
| `current_period_start` | TIMESTAMP | Début de la période en cours |
| `current_period_end` | TIMESTAMP | Fin de la période en cours |
| `discounts` | STRING | Remises appliquées (JSON) |
| `created` | TIMESTAMP | Date de création |
| `metadata` | STRING | Métadonnées |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `price_unit_amount` | INTEGER | Montant unitaire en centimes |
| `quantity` | INTEGER | Quantité |

</details>

## Tables de faits

### Disputes

Litiges de paiement et rétrofacturations.

Table: `disputes`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant unique |
| `currency` | STRING | Devise |
| `status` | STRING | Statut du litige |
| `reason` | STRING | Motif du litige |
| `charge` | STRING | ID du prélèvement contesté |
| `payment_intent` | STRING | ID du PaymentIntent |
| `is_charge_refundable` | BOOLEAN | Le paiement est remboursable |
| `balance_transactions` | STRING | Transactions de solde (JSON) |
| `evidence_due_by` | TIMESTAMP | Date limite de soumission des preuves |
| `evidence_has_evidence` | BOOLEAN | Preuves soumises |
| `evidence_past_due` | BOOLEAN | Date limite des preuves dépassée |
| `evidence_submission_count` | INTEGER | Nombre de soumissions de preuves |
| `network_reason_code` | STRING | Code motif du réseau de cartes |
| `livemode` | BOOLEAN | Mode live |
| `created` | TIMESTAMP | Date de création |
| `metadata` | STRING | Métadonnées |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `amount` | INTEGER | Montant contesté en centimes |

</details>

### Invoice Payments

Paiements de factures Stripe, un par tentative de paiement liée à une facture.

Table: `invoice_payments`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant unique |
| `invoice` | STRING | ID de la facture |
| `status` | STRING | Statut : open, paid ou canceled |
| `currency` | STRING | Code de devise ISO à trois lettres |
| `is_default` | BOOLEAN | Indique s'il s'agit du paiement par défaut de la facture |
| `payment_type` | STRING | Type de paiement : charge, payment_intent ou payment_record |
| `payment_intent` | STRING | ID du PaymentIntent |
| `charge` | STRING | ID du paiement, renseigné uniquement quand le paiement n'a pas de PaymentIntent |
| `payment_record` | STRING | ID de l'enregistrement de paiement |
| `paid_at` | TIMESTAMP | Date de paiement |
| `canceled_at` | TIMESTAMP | Date d'annulation |
| `livemode` | BOOLEAN | Mode live |
| `created` | TIMESTAMP | Date de création |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `amount_requested` | INTEGER | Montant demandé en centimes |
| `amount_paid` | INTEGER | Montant payé en centimes, vide tant que non payé |

</details>

### Invoices

Factures Stripe, une par facture.

Table: `invoices`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant unique |
| `number` | STRING | Numéro de facture affiché au client |
| `customer` | STRING | ID du client |
| `customer_email` | STRING | E-mail du client à la finalisation |
| `customer_name` | STRING | Nom du client à la finalisation |
| `status` | STRING | Statut : draft, open, paid, uncollectible ou void |
| `billing_reason` | STRING | Motif de création de la facture |
| `collection_method` | STRING | Méthode d'encaissement : charge_automatically ou send_invoice |
| `currency` | STRING | Code de devise ISO à trois lettres |
| `starting_balance` | INTEGER | Solde du client avant la facture, en centimes |
| `ending_balance` | INTEGER | Solde du client après la facture, en centimes |
| `attempt_count` | INTEGER | Nombre de tentatives de paiement |
| `attempted` | BOOLEAN | Indique si une tentative de paiement a eu lieu |
| `auto_advance` | BOOLEAN | Indique si Stripe fait avancer la facture automatiquement |
| `description` | STRING | Description |
| `subscription` | STRING | ID de l'abonnement parent |
| `quote` | STRING | ID du devis parent |
| `parent_type` | STRING | Type de parent : subscription_details ou quote_details |
| `default_payment_method` | STRING | ID du moyen de paiement par défaut |
| `on_behalf_of` | STRING | Compte pour lequel la facture est émise |
| `discounts` | STRING | ID des remises |
| `total_taxes` | STRING | Taxes appliquées, en JSON |
| `hosted_invoice_url` | STRING | URL de la page de facture hébergée |
| `invoice_pdf` | STRING | URL du PDF de la facture |
| `period_start` | TIMESTAMP | Début de la période de consommation |
| `period_end` | TIMESTAMP | Fin de la période de consommation |
| `due_date` | TIMESTAMP | Date d'échéance |
| `effective_at` | TIMESTAMP | Date de prise d'effet de la facture |
| `finalized_at` | TIMESTAMP | Date de finalisation |
| `paid_at` | TIMESTAMP | Date de paiement |
| `voided_at` | TIMESTAMP | Date d'annulation |
| `marked_uncollectible_at` | TIMESTAMP | Date de passage en irrécouvrable |
| `livemode` | BOOLEAN | Mode live |
| `created` | TIMESTAMP | Date de création |
| `metadata` | STRING | Métadonnées |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `amount_due` | INTEGER | Montant dû en centimes |
| `amount_paid` | INTEGER | Montant payé en centimes |
| `amount_remaining` | INTEGER | Montant restant en centimes |
| `amount_overpaid` | INTEGER | Montant trop-perçu en centimes |
| `amount_shipping` | INTEGER | Montant de la livraison en centimes |
| `subtotal` | INTEGER | Sous-total avant remises et taxes, en centimes |
| `subtotal_excluding_tax` | INTEGER | Sous-total HT en centimes |
| `total` | INTEGER | Total après remises et taxes, en centimes |
| `total_excluding_tax` | INTEGER | Total HT en centimes |

</details>

### Meter Event Summaries

Récapitulatifs de consommation des abonnements facturés via Billing Meters, le système qui a remplacé les usage records.

Table: `meter_event_summaries`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant unique |
| `meter` | STRING | ID du compteur de consommation |
| `customer` | STRING | ID du client facturé |
| `subscription_item` | STRING | ID de l'élément d'abonnement parent |
| `subscription` | STRING | ID de l'abonnement parent |
| `start_time` | TIMESTAMP | Début de la fenêtre d'agrégation |
| `end_time` | TIMESTAMP | Fin de la fenêtre d'agrégation |
| `livemode` | BOOLEAN | Mode live |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `aggregated_value` | FLOAT | Consommation agrégée sur la fenêtre |

</details>

### Order Returns

Retours de commande (API bêta).

Table: `order_returns`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant unique |
| `order` | STRING | ID de la commande |
| `currency` | STRING | Devise |
| `refund` | STRING | ID du remboursement |
| `livemode` | BOOLEAN | Mode live |
| `created` | TIMESTAMP | Date de création |
| `items` | STRING | Articles retournés (JSON) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `amount` | INTEGER | Montant retourné en centimes |

</details>

### Payment Intents

Payment intents Stripe, un par transaction.

Table: `payment_intents`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant unique |
| `currency` | STRING | Devise |
| `status` | STRING | Statut |
| `customer` | STRING | ID du client |
| `payment_method` | STRING | ID du moyen de paiement |
| `description` | STRING | Description |
| `application` | STRING | ID de l'application Connect |
| `canceled_at` | TIMESTAMP | Date d'annulation |
| `cancellation_reason` | STRING | Motif d'annulation |
| `capture_method` | STRING | Méthode de capture |
| `confirmation_method` | STRING | Méthode de confirmation |
| `latest_charge` | STRING | ID du dernier prélèvement |
| `on_behalf_of` | STRING | Compte pour le compte duquel le paiement est effectué |
| `receipt_email` | STRING | E-mail du reçu |
| `setup_future_usage` | STRING | Usage futur prévu |
| `statement_descriptor` | STRING | Libellé de relevé bancaire |
| `statement_descriptor_suffix` | STRING | Suffixe du libellé de relevé bancaire |
| `transfer_group` | STRING | Groupe de transfert |
| `shipping_name` | STRING | Nom du destinataire |
| `shipping_phone` | STRING | Numéro de téléphone de livraison |
| `shipping_address_city` | STRING | Ville de livraison |
| `shipping_address_country` | STRING | Pays de livraison |
| `shipping_address_line1` | STRING | Ligne 1 de l'adresse de livraison |
| `shipping_address_postal_code` | STRING | Code postal de livraison |
| `livemode` | BOOLEAN | Mode live |
| `created` | TIMESTAMP | Date de création |
| `metadata` | STRING | Métadonnées |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `amount` | INTEGER | Montant total en centimes |
| `amount_capturable` | INTEGER | Montant pouvant être capturé |
| `amount_received` | INTEGER | Montant reçu |
| `application_fee_amount` | INTEGER | Frais d'application en centimes |

</details>

### Refunds

Remboursements émis aux clients.

Table: `refunds`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant unique |
| `currency` | STRING | Devise |
| `status` | STRING | Statut |
| `charge` | STRING | ID du prélèvement remboursé |
| `payment_intent` | STRING | ID du PaymentIntent |
| `reason` | STRING | Motif du remboursement |
| `description` | STRING | Description |
| `balance_transaction` | STRING | ID de la transaction de solde |
| `failure_balance_transaction` | STRING | Transaction de solde d'ajustement après un échec |
| `failure_reason` | STRING | Motif de l'échec |
| `instructions_email` | STRING | E-mail auquel sont envoyées les instructions de remboursement |
| `receipt_number` | STRING | Numéro du reçu |
| `source_transfer_reversal` | STRING | ID de l'annulation du transfert source |
| `transfer_reversal` | STRING | ID de l'annulation du transfert |
| `created` | TIMESTAMP | Date de création |
| `metadata` | STRING | Métadonnées |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `amount` | INTEGER | Montant remboursé en centimes |

</details>

### Setup Intents

Moyens de paiement enregistrés pour un usage ultérieur, un enregistrement par configuration.

Table: `setup_intents`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant unique |
| `status` | STRING | Statut |
| `customer` | STRING | ID du client |
| `payment_method` | STRING | ID du moyen de paiement |
| `usage` | STRING | Usage (on_session, off_session) |
| `description` | STRING | Description |
| `application` | STRING | ID de l'application Connect |
| `attach_to_self` | BOOLEAN | Rattaché au compte Stripe lui-même |
| `cancellation_reason` | STRING | Motif d'annulation |
| `latest_attempt` | STRING | ID de la dernière tentative |
| `mandate` | STRING | ID du mandat |
| `on_behalf_of` | STRING | Compte auquel la configuration est destinée |
| `single_use_mandate` | STRING | ID du mandat à usage unique |
| `livemode` | BOOLEAN | Mode live |
| `created` | TIMESTAMP | Date de création |
| `metadata` | STRING | Métadonnées |

</details>

### Subscriptions

Abonnements des clients et leur cycle de facturation.

Table: `subscriptions`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant unique |
| `customer` | STRING | ID du client |
| `status` | STRING | Statut de l'abonnement |
| `currency` | STRING | Devise |
| `description` | STRING | Description |
| `application` | STRING | ID de l'application Connect |
| `automatic_tax_enabled` | BOOLEAN | Taxe automatique activée |
| `billing_cycle_anchor` | TIMESTAMP | Date d'ancrage du cycle de facturation |
| `collection_method` | STRING | Méthode d'encaissement |
| `days_until_due` | INTEGER | Jours avant échéance |
| `default_payment_method` | STRING | Moyen de paiement par défaut |
| `default_source` | STRING | Source de paiement par défaut |
| `cancel_at` | TIMESTAMP | Date d'annulation programmée |
| `cancel_at_period_end` | BOOLEAN | Annulation en fin de période |
| `canceled_at` | TIMESTAMP | Date d'annulation |
| `cancellation_details_reason` | STRING | Motif d'annulation |
| `cancellation_details_feedback` | STRING | Retour du client sur la résiliation |
| `cancellation_details_comment` | STRING | Commentaire d'annulation |
| `ended_at` | TIMESTAMP | Date de fin |
| `latest_invoice` | STRING | ID de la dernière facture |
| `on_behalf_of` | STRING | Compte pour le compte duquel le paiement est effectué |
| `pending_setup_intent` | STRING | SetupIntent en attente |
| `schedule` | STRING | ID du planning associé |
| `start_date` | TIMESTAMP | Date de début |
| `trial_start` | TIMESTAMP | Début de l'essai |
| `trial_end` | TIMESTAMP | Fin de l'essai |
| `test_clock` | STRING | ID de l'horloge de test |
| `livemode` | BOOLEAN | Mode live |
| `created` | TIMESTAMP | Date de création |
| `metadata` | STRING | Métadonnées |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `application_fee_percent` | FLOAT | Pourcentage des frais d'application |

</details>

### Usage Record Summaries

Récapitulatifs de consommation des abonnements à l'usage.

Table: `usage_record_summaries`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant unique |
| `subscription_item` | STRING | ID de l'élément d'abonnement parent |
| `invoice` | STRING | ID de la facture |
| `period_start` | TIMESTAMP | Début de la période |
| `period_end` | TIMESTAMP | Fin de la période |
| `livemode` | BOOLEAN | Mode live |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `total_usage` | INTEGER | Consommation totale sur la période |

</details>

<!-- End of the pre-built reports -->

## Notes

* **Données historiques** : l'API de Stripe donne accès à tout l'historique, sans limite de date. Toutefois, les premières synchronisations de gros volumes de données peuvent prendre plusieurs heures.

***

## Dépannage

<details>

<summary>Problèmes de connexion</summary>

* Vérifiez que votre clé API est correcte et n'a pas été révoquée
* Assurez-vous que la clé API dispose des autorisations de lecture requises pour toutes les tables sélectionnées
* Vérifiez que vous utilisez le bon mode (test ou live), en cohérence avec votre clé API
* Confirmez que votre compte Stripe est actif et non restreint

</details>

<details>

<summary>Données manquantes</summary>

* Certains objets peuvent être filtrés par l'API de Stripe selon la configuration du compte
* Vérifiez que la plage de dates de votre synchronisation inclut la période attendue

</details>

<details>

<summary>Performance de la synchronisation</summary>

* Les gros volumes de données (plusieurs millions d'enregistrements) peuvent nécessiter plusieurs heures pour la synchronisation initiale
* Envisagez de réduire la fenêtre de rattrapage pour des synchronisations incrémentales plus rapides
* Désélectionnez les tables inutilisées pour améliorer la performance de la synchronisation

</details>

<details>

<summary>Besoin d'aide ?</summary>

Contactez le support de QUANTI: à l'adresse [support@quanti.io](mailto:support@quanti.io) ou consultez notre documentation complète sur [www.quanti.io/learn/fr](https://www.quanti.io/learn/fr)

Pour les questions propres à l'API de Stripe, reportez-vous à la [documentation officielle de Stripe](https://stripe.com/docs/api)

</details>

### apiKey : quelle clé Stripe créer, et avec quelles autorisations

Authentifie chaque appel que QUANTI: adresse à l'API de Stripe. Le connecteur ne fait que lire, et n'écrit jamais rien dans votre compte Stripe.

**Où la trouver**

Stripe Dashboard > Developers > API keys > Create restricted key. Stripe vous demande d'abord comment vous utiliserez la clé : choisissez **Send this key to a third-party application**, QUANTI: étant ce tiers. Il demande ensuite le **name** et l'**URL** de ce tiers : saisissez `QUANTI Integration` et `https://app.quanti.io`. Ce sont deux libellés que Stripe conserve à côté de la clé dans votre liste de clés API, et aucun des deux ne restreint les endroits où la clé peut être utilisée. Cochez ensuite **Customise permissions for this key** et accordez **Read** sur : Account, Customers, PaymentIntents, Refunds, Disputes, SetupIntents, Products, Prices, Shipping rates, Subscriptions, Subscription items, Usage records et Orders. Usage records alimente le rapport **usage_record_summaries** et Orders alimente le rapport **order_returns**. Ces deux rapports sont sélectionnés par défaut : si vous omettez l'une de ces autorisations, désélectionnez le rapport correspondant au moment de choisir vos pre-built reports. Laissez toutes les autres autorisations sur **None**. Copiez la clé, qui commence par `rk_live_` (ou `rk_test_` en test mode). **Account : Read n'est pas facultatif** : QUANTI: appelle `/v1/account` à l'étape de vérification pour identifier et nommer votre compte Stripe, si bien qu'une clé qui ne peut pas lire les informations du compte est rejetée comme clé invalide.

**Pourquoi c'est important**

Ignorer **Usage records** ou **Orders** parce qu'ils semblent facultatifs. La clé est acceptée et la plupart des rapports se synchronisent, la configuration paraît donc terminée. Mais les rapports usage_record_summaries et order_returns échouent à chaque exécution avec un 403 "Permission denied", et l'erreur de Stripe nomme l'autorisation manquante (`usage_record_read`, `order_read`). Ajoutez l'autorisation à la clé existante depuis la page des clés API de Stripe, ou désélectionnez le rapport. Coller la clé secrète standard (`sk_live_...`) au lieu d'une clé restreinte. Le champ de QUANTI: l'accepte et la synchronisation fonctionne parfaitement, rien ne signale donc jamais de problème. Mais cette clé donne un accès complet en écriture à votre compte Stripe, et elle se trouve désormais dans une intégration tierce. Dans la toute première boîte de dialogue, **Power an integration you built** et **Authorize an AI agent** produisent tous deux une clé utilisable, le mauvais choix n'apparaît donc jamais comme une erreur. Seul **Send this key to a third-party application** décrit ce qu'est réellement QUANTI:, et garde la piste d'audit de Stripe fidèle quant à l'identité du détenteur de la clé. Enfin, le champ **URL** ressemble à un paramètre de sécurité : soit les utilisateurs y saisissent leur propre site web, ce qui rend la liste des clés illisible le jour où ils vérifient qui détient quoi, soit ils s'arrêtent et contactent le support. C'est un libellé, rien de plus. Ce qui limite la clé, c'est l'ensemble des autorisations que vous avez accordées.

