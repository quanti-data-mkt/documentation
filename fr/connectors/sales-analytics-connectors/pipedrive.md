---
description: 'Connectez Pipedrive à QUANTI: en suivant notre guide de configuration.'
---

# Pipedrive

{% hint style="info" %}
Synchronisez votre CRM Pipedrive dans votre data warehouse : deals, leads, contacts, activités, produits, statistiques de pipeline et champs personnalisés (20 rapports).
{% endhint %}

***

## Prérequis

* Un compte Pipedrive.
* Un utilisateur Pipedrive dont le jeu d'autorisations permet d'accéder au jeton d'API.

***

## Authentification

Le connecteur utilise un **jeton d'API personnel** Pipedrive. Le jeton détermine ce qui est synchronisé : chaque jeton appartient à un utilisateur dans une société Pipedrive, et QUANTI: lit les données de cette société telles que cet utilisateur peut y accéder.

{% hint style="warning" %}
Le jeton d'API donne accès à votre compte Pipedrive. Ne le partagez qu'avec QUANTI:. Un utilisateur qui appartient à plusieurs sociétés Pipedrive a un jeton différent pour chaque société.
{% endhint %}

### Trouvez votre jeton d'API

1. Connectez-vous à Pipedrive.
2. Cliquez sur le nom de votre compte (en haut à droite), puis sur **Company settings > Personal preferences > API**, ou ouvrez directement `https://app.pipedrive.com/settings/api`.
3. Copiez votre **jeton d'API personnel**.

{% hint style="info" %}
Si l'onglet **API** est absent, votre jeu d'autorisations ne permet pas d'accéder au jeton d'API. Demandez à un administrateur Pipedrive d'activer **Access their own API token** dans **Settings > Manage users > Permission sets**.
{% endhint %}

***

## Instructions de configuration

{% stepper %}
{% step %}
**Copiez votre jeton d'API**

Dans Pipedrive, ouvrez **Company settings > Personal preferences > API** et copiez votre jeton d'API personnel.
{% endstep %}

{% step %}
**Saisissez votre jeton d'API dans QUANTI:**

Collez le jeton dans le champ **API Token**.
{% endstep %}

{% step %}
**Choisissez vos rapports**

Choisissez les rapports à synchroniser, puis créez le connecteur.
{% endstep %}
{% endstepper %}

***

## Modèle de données

```mermaid
erDiagram
    pipelines ||--o{ stages : "has"
    pipelines ||--o{ deals : "contains"
    stages ||--o{ deals : "current stage"
    organizations ||--o{ persons : "employs"
    organizations ||--o{ deals : "has"
    persons ||--o{ deals : "has"
    users ||--o{ deals : "owns"
    deals ||--o{ activities : "has"
    deals ||--o{ deal_products : "contains"
    products ||--o{ deal_products : "sold in"
    deals ||--o{ installments : "billed in"
    leads ||--o| deals : "converted to"
    activity_types ||--o{ activities : "types"
```

***

## Pipeline de vente

### Deals

Deals mis à jour chaque jour (une ligne par version, à dédupliquer sur id avec le update_time le plus récent).

Table : `deals` · Jointures : `person_id` → persons, `org_id` → organizations, `owner_id` → users, `pipeline_id` → pipelines, `stage_id` → stages, `source_lead_id` → leads

{% hint style="info" %}
Cette table peut contenir plusieurs lignes par enregistrement. Conservez la dernière ligne par `id` (`update_time` le plus récent) pour obtenir l'état actuel.
{% endhint %}

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | ID du deal |
| `title` | STRING | Titre du deal |
| `owner_id` | INTEGER | ID de l'utilisateur propriétaire du deal |
| `person_id` | INTEGER | ID de la personne liée au deal |
| `org_id` | INTEGER | ID de l'organisation liée au deal |
| `pipeline_id` | INTEGER | ID du pipeline associé au deal |
| `stage_id` | INTEGER | ID de l'étape du deal |
| `currency` | STRING | Devise associée au deal |
| `add_time` | TIMESTAMP | Date et heure de création du deal |
| `update_time` (clé) | TIMESTAMP | Date et heure de dernière mise à jour du deal |
| `stage_change_time` | TIMESTAMP | Date et heure de dernière mise à jour de l'étape du deal |
| `is_deleted` | BOOLEAN | Indique si le deal est supprimé ou non |
| `is_archived` | BOOLEAN | Indique si le deal est archivé ou non |
| `status` | STRING | Statut du deal |
| `probability` | INTEGER | Probabilité de succès du deal, en pourcentage |
| `lost_reason` | STRING | Raison de la perte du deal |
| `visible_to` | INTEGER | Visibilité du deal |
| `close_time` | TIMESTAMP | Date et heure de clôture du deal |
| `won_time` | TIMESTAMP | Date et heure du passage du deal au statut gagné |
| `lost_time` | TIMESTAMP | Date et heure du passage du deal au statut perdu |
| `expected_close_date` | DATE | Date de clôture prévue du deal |
| `label_ids` | JSON | ID des étiquettes attribuées au deal |
| `origin` | STRING | Manière dont ce deal a été créé. Le champ `origin` est défini par Pipedrive à la création du deal et ne peut pas être modifié. |
| `origin_id` | STRING | ID facultatif permettant de préciser l'origine du deal, par exemple quelle intégration API a créé ce deal. |
| `channel` | INTEGER | ID du canal marketing à partir duquel ce deal a été créé. Les canaux marketing reconnus peuvent être configurés dans vos <a href="https://app.pipedrive.com/settings/fields" target="_blank" rel="noopener noreferrer">Company settings</a>. |
| `channel_id` | STRING | ID facultatif permettant de préciser le canal marketing. |
| `source_lead_id` | STRING | ID du lead si le deal a été converti à partir d'un lead. Inclus uniquement s'il est demandé via le paramètre include_fields. |
| `custom_fields` | JSON | Objet dont chaque clé représente un champ personnalisé. Tous les champs personnalisés sont référencés par des hachages de 40 caractères générés aléatoirement. Pour effacer la valeur d'un champ personnalisé, définissez-la sur `null`. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `value` | FLOAT | Valeur du deal |
| `arr` | FLOAT | Disponible uniquement à partir de l'offre Growth Revenu récurrent annuel (Annual Recurring Revenue) du deal Null si aucun produit n'est rattaché au deal |
| `mrr` | FLOAT | Disponible uniquement à partir de l'offre Growth Revenu récurrent mensuel (Monthly Recurring Revenue) du deal Null si aucun produit n'est rattaché au deal |
| `acv` | FLOAT | Disponible uniquement à partir de l'offre Growth Valeur annuelle du contrat (Annual Contract Value) du deal Null si aucun produit n'est rattaché au deal |

</details>

### Archived deals

Deals archivés mis à jour chaque jour. Les deals archivés ne sont plus renvoyés par le point d'entrée (endpoint) des deals depuis le 15/07/2025.

Table : `deals_archived` · Jointures : mêmes clés que deals. Les deals archivés ne sont plus renvoyés avec les deals actifs depuis le 15/07/2025 : combinez les deux tables (`UNION ALL`) pour un historique complet

{% hint style="info" %}
Cette table peut contenir plusieurs lignes par enregistrement. Conservez la dernière ligne par `id` (`update_time` le plus récent) pour obtenir l'état actuel.
{% endhint %}

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | ID du deal |
| `title` | STRING | Titre du deal |
| `owner_id` | INTEGER | ID de l'utilisateur propriétaire du deal |
| `person_id` | INTEGER | ID de la personne liée au deal |
| `org_id` | INTEGER | ID de l'organisation liée au deal |
| `pipeline_id` | INTEGER | ID du pipeline associé au deal |
| `stage_id` | INTEGER | ID de l'étape du deal |
| `currency` | STRING | Devise associée au deal |
| `add_time` | TIMESTAMP | Date et heure de création du deal |
| `update_time` (clé) | TIMESTAMP | Date et heure de dernière mise à jour du deal |
| `stage_change_time` | TIMESTAMP | Date et heure de dernière mise à jour de l'étape du deal |
| `is_deleted` | BOOLEAN | Indique si le deal est supprimé ou non |
| `is_archived` | BOOLEAN | Indique si le deal est archivé ou non |
| `status` | STRING | Statut du deal |
| `probability` | INTEGER | Probabilité de succès du deal, en pourcentage |
| `lost_reason` | STRING | Raison de la perte du deal |
| `visible_to` | INTEGER | Visibilité du deal |
| `close_time` | TIMESTAMP | Date et heure de clôture du deal |
| `won_time` | TIMESTAMP | Date et heure du passage du deal au statut gagné |
| `lost_time` | TIMESTAMP | Date et heure du passage du deal au statut perdu |
| `expected_close_date` | DATE | Date de clôture prévue du deal |
| `label_ids` | JSON | ID des étiquettes attribuées au deal |
| `origin` | STRING | Manière dont ce deal a été créé. Le champ `origin` est défini par Pipedrive à la création du deal et ne peut pas être modifié. |
| `origin_id` | STRING | ID facultatif permettant de préciser l'origine du deal, par exemple quelle intégration API a créé ce deal. |
| `channel` | INTEGER | ID du canal marketing à partir duquel ce deal a été créé. Les canaux marketing reconnus peuvent être configurés dans vos <a href="https://app.pipedrive.com/settings/fields" target="_blank" rel="noopener noreferrer">Company settings</a>. |
| `channel_id` | STRING | ID facultatif permettant de préciser le canal marketing. |
| `source_lead_id` | STRING | ID du lead si le deal a été converti à partir d'un lead. Inclus uniquement s'il est demandé via le paramètre include_fields. |
| `custom_fields` | JSON | Objet dont chaque clé représente un champ personnalisé. Tous les champs personnalisés sont référencés par des hachages de 40 caractères générés aléatoirement. Pour effacer la valeur d'un champ personnalisé, définissez-la sur `null`. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `value` | FLOAT | Valeur du deal |
| `arr` | FLOAT | Disponible uniquement à partir de l'offre Growth Revenu récurrent annuel (Annual Recurring Revenue) du deal Null si aucun produit n'est rattaché au deal |
| `mrr` | FLOAT | Disponible uniquement à partir de l'offre Growth Revenu récurrent mensuel (Monthly Recurring Revenue) du deal Null si aucun produit n'est rattaché au deal |
| `acv` | FLOAT | Disponible uniquement à partir de l'offre Growth Valeur annuelle du contrat (Annual Contract Value) du deal Null si aucun produit n'est rattaché au deal |

</details>

### Pipelines

Tous les pipelines de vente, entièrement rechargés à chaque exécution.

Table : `pipelines` · Jointures : `id` ← deals.pipeline_id, stages.pipeline_id


<details>
<summary>Colonnes</summary>

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | ID du pipeline |
| `name` | STRING | Nom du pipeline |
| `order_nr` | INTEGER | Définit l'ordre des pipelines. Le pipeline dont le `order_nr` est le plus bas est considéré comme le pipeline par défaut. |
| `is_deleted` | BOOLEAN | Indique si ce pipeline est marqué comme supprimé ou non |
| `is_deal_probability_enabled` | BOOLEAN | Indique si la probabilité des deals est désactivée ou activée pour ce pipeline |
| `add_time` | TIMESTAMP | Date de création du pipeline |
| `update_time` | TIMESTAMP | Date de mise à jour du pipeline |

</details>

### Stages

Toutes les étapes de pipeline, entièrement rechargées à chaque exécution.

Table : `stages` · Jointures : `id` ← deals.stage_id, `pipeline_id` → pipelines


<details>
<summary>Colonnes</summary>

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | ID de l'étape |
| `order_nr` | INTEGER | Définit l'ordre de l'étape |
| `name` | STRING | Nom de l'étape |
| `is_deleted` | BOOLEAN | Indique si l'étape est marquée comme supprimée ou non |
| `deal_probability` | INTEGER | Probabilité de succès du deal, en pourcentage. Utilisée et affichée lorsque les valeurs pondérées des deals sont utilisées. |
| `pipeline_id` | INTEGER | ID du pipeline auquel ajouter l'étape |
| `is_deal_rot_enabled` | BOOLEAN | Indique si les deals de cette étape peuvent devenir inactifs (rotten) |
| `days_to_rotten` | INTEGER | Nombre de jours au bout desquels les deals non mis à jour dans cette étape deviennent inactifs. S'applique uniquement si `is_deal_rot_enabled` est défini. |
| `add_time` | TIMESTAMP | Date de création de l'étape |
| `update_time` | TIMESTAMP | Date de mise à jour de l'étape |

</details>

### Deal products

Produits rattachés à chaque deal (lignes de produits), entièrement rechargés à chaque exécution.

Table : `deal_products` · Jointures : `deal_id` → deals, `product_id` → products


<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | ID du produit de deal (l'ID du produit rattaché au deal) |
| `deal_id` | INTEGER | ID du deal |
| `name` | STRING | Nom du produit |
| `product_id` | INTEGER | ID du produit |
| `product_variation_id` | INTEGER | ID de la variante du produit |
| `order_nr` | INTEGER | Numéro d'ordre du produit dans le deal |
| `add_time` | TIMESTAMP | Date et heure auxquelles le produit a été ajouté au deal |
| `update_time` | TIMESTAMP | Date et heure de la dernière mise à jour du produit de deal |
| `comments` | STRING | Commentaires sur le produit |
| `currency` | STRING | Devise associée au produit de deal |
| `discount_type` | STRING | Type de la valeur de la remise |
| `tax_method` | STRING | Option de taxe à appliquer aux produits. Avec `inclusive`, le pourcentage de taxe est déjà inclus dans le prix. Avec `exclusive`, la taxe n'est pas incluse dans le prix. Avec `none`, aucune taxe n'est ajoutée. Utilisez le champ `tax` pour définir le pourcentage de taxe. |
| `is_enabled` | BOOLEAN | Indique si ce produit est activé pour le deal |
| `billing_frequency` | STRING | Disponible uniquement à partir de l'offre Growth Fréquence à laquelle un client est facturé pour l'accès à un service ou à un produit Pour définir un `billing_frequency` différent de `one-time`, le deal ne doit pas avoir d'échéances associées Un deal peut avoir jusqu'à 20 produits rattachés avec un `billing_frequency` différent de… |
| `billing_frequency_cycles` | INTEGER | Disponible uniquement à partir de l'offre Growth Nombre de répétitions de la fréquence de facturation pour un produit d'un deal Lorsque `billing_frequency` vaut `one-time`, ce champ doit être `null` Lorsque `billing_frequency` vaut `weekly`, ce champ ne peut pas être `null` Pour toutes les autres valeurs de… |
| `billing_start_date` | DATE | Disponible uniquement à partir de l'offre Growth Date de début de facturation. Doit être comprise entre 10 ans dans le passé et 10 ans dans le futur |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `sum` | FLOAT | Somme de tous les produits rattachés au deal |
| `tax` | FLOAT | Taxe du produit |
| `discount` | FLOAT | Valeur de la remise. Le champ `discount_type` permet de préciser si la valeur est un montant ou un pourcentage |
| `quantity` | FLOAT | Quantité du produit |
| `item_price` | FLOAT | Prix du produit |

</details>

### Products

Produits mis à jour chaque jour (une ligne par version, à dédupliquer sur id).

Table : `products` · Jointures : `id` ← deal_products.product_id

{% hint style="info" %}
Cette table peut contenir plusieurs lignes par enregistrement. Conservez la dernière ligne par `id` (`update_time` le plus récent) pour obtenir l'état actuel.
{% endhint %}

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | ID du produit |
| `name` | STRING | Nom du produit |
| `code` | STRING | Code du produit |
| `unit` | STRING | Unité dans laquelle ce produit est vendu |
| `is_deleted` | BOOLEAN | Indique si ce produit sera marqué comme supprimé ou non |
| `is_linkable` | BOOLEAN | Indique si ce produit peut être ajouté à un deal ou non |
| `visible_to` | JSON | Visible par |
| `owner_id` | INTEGER | ID de l'utilisateur Pipedrive propriétaire du produit |
| `add_time` | TIMESTAMP | Date et heure auxquelles le produit a été ajouté |
| `update_time` (clé) | TIMESTAMP | Date et heure de la dernière mise à jour du produit |
| `description` | STRING | Description du produit |
| `category` | STRING | Catégorie du produit |
| `custom_fields` | JSON | Objet dont chaque clé représente un champ personnalisé. Tous les champs personnalisés sont référencés par des hachages de 40 caractères générés aléatoirement. Pour effacer la valeur d'un champ personnalisé, définissez-la sur `null`. |
| `billing_frequency` | STRING | Disponible uniquement à partir de l'offre Growth Fréquence à laquelle un client est facturé pour l'accès à un service ou à un produit |
| `billing_frequency_cycles` | INTEGER | Disponible uniquement à partir de l'offre Growth Nombre de répétitions de la fréquence de facturation pour un produit d'un deal Lorsque `billing_frequency` vaut `one-time`, ce champ doit être `null` Lorsque `billing_frequency` vaut `weekly`, ce champ ne peut pas être `null` Pour toutes les autres valeurs de… |
| `prices` | JSON | Prix du produit dans différentes devises |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `tax` | FLOAT | Pourcentage de taxe |

</details>

### Deal installments

Échéances de chaque deal, entièrement rechargées à chaque exécution. Nécessite l'offre Pipedrive Growth ou supérieure.

Table : `installments` · Jointures : `deal_id` → deals


{% hint style="warning" %}
Ce rapport dépend de votre offre Pipedrive. Si votre offre ne l'inclut pas, la synchronisation affiche un avertissement et les autres rapports sont tout de même chargés.
{% endhint %}

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | ID de l'échéance |
| `billing_date` | STRING | Date à laquelle l'échéance sera facturée. |
| `description` | STRING | Nom de l'échéance. |
| `deal_id` | INTEGER | ID du deal auquel l'échéance a été ajoutée. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `amount` | FLOAT | Montant de l'échéance. |

</details>

### Pipeline conversion statistics

Statistiques de conversion par étape de chaque pipeline, une ligne par pipeline et par jour.

Table : `pipeline_conversion_stats` · Jointures : `pipeline_id` → pipelines (à convertir en INTEGER), `stats_date`


<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `pipeline_id` (clé) | STRING | ID du pipeline |
| `stats_date` (clé) | DATE | Jour couvert par les statistiques (start_date = end_date) |
| `stage_conversions` | JSON | Conversions par étape |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `won_conversion` | INTEGER | Conversion gagnée |
| `lost_conversion` | INTEGER | Conversion perdue |

</details>

### Pipeline movement statistics

Statistiques de mouvement des deals de chaque pipeline (nouveaux, gagnés, perdus, laissés ouverts), une ligne par pipeline et par jour. Les montants par devise ne sont pas chargés.

Table : `pipeline_movement_stats` · Jointures : `pipeline_id` → pipelines (à convertir en INTEGER), `stats_date`


<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `pipeline_id` (clé) | STRING | ID du pipeline |
| `stats_date` (clé) | DATE | Jour couvert par les statistiques (start_date = end_date) |
| `new_deals_deals_ids` | JSON | ID des deals qui ont été déplacés |
| `deals_left_open_deals_ids` | JSON | ID des deals qui ont été déplacés |
| `won_deals_deals_ids` | JSON | ID des deals qui ont été déplacés |
| `lost_deals_deals_ids` | JSON | ID des deals qui ont été déplacés |
| `average_age_in_days_across_all_stages` | INTEGER | Âge moyen des deals déplacés, toutes étapes confondues |
| `average_age_in_days_by_stages` | JSON | Âge moyen des deals déplacés, par étape |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `movements_between_stages_count` | INTEGER | Nombre de deals qui ont été déplacés d'une étape à une autre |
| `new_deals_count` | INTEGER | Nombre de deals |
| `deals_left_open_count` | INTEGER | Nombre de deals |
| `won_deals_count` | INTEGER | Nombre de deals |
| `lost_deals_count` | INTEGER | Nombre de deals |

</details>

***

## Leads

### Leads

Leads mis à jour chaque jour (une ligne par version, à dédupliquer sur id).

Table : `leads` · Jointures : `id` ← deals.source_lead_id, `person_id` → persons, `organization_id` → organizations, `label_ids` → lead_labels

{% hint style="info" %}
Cette table peut contenir plusieurs lignes par enregistrement. Conservez la dernière ligne par `id` (`update_time` le plus récent) pour obtenir l'état actuel.
{% endhint %}

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | ID unique du lead au format UUID |
| `title` | STRING | Titre du lead |
| `owner_id` | INTEGER | ID de l'utilisateur propriétaire du lead |
| `creator_id` | INTEGER | ID de l'utilisateur qui a créé le lead |
| `label_ids` | STRING | ID des étiquettes de lead associées au lead |
| `person_id` | INTEGER | ID de la personne à laquelle ce lead est lié |
| `organization_id` | INTEGER | ID de l'organisation à laquelle ce lead est lié |
| `source_name` | STRING | Définit la provenance du lead. Vaut `API` si le lead a été créé via l'API publique et `Manually created` s'il a été créé manuellement dans l'interface. |
| `origin` | STRING | Manière dont ce lead a été créé. Le champ `origin` est défini par Pipedrive à la création du lead et ne peut pas être modifié. |
| `origin_id` | STRING | ID facultatif permettant de préciser l'origine du lead, par exemple quelle intégration API a créé ce lead. |
| `channel` | INTEGER | ID du canal marketing à partir duquel ce lead a été créé. Les canaux marketing reconnus peuvent être configurés dans vos <a href="https://app.pipedrive.com/settings/fields" target="_blank" rel="noopener noreferrer">Company settings</a>. |
| `channel_id` | STRING | ID facultatif permettant de préciser le canal marketing. |
| `source_deal_id` | INTEGER | ID du deal si le lead a été converti à partir d'un deal. |
| `is_archived` | BOOLEAN | Indicateur précisant si le lead est archivé ou non |
| `archive_reason` | STRING | Raison de l'archivage du lead. Effacée automatiquement lorsque le lead est désarchivé. |
| `was_seen` | BOOLEAN | Indicateur précisant si le lead a été vu par quelqu'un dans l'interface Pipedrive |
| `value_currency` | STRING | Devise de la valeur |
| `expected_close_date` | DATE | Date à laquelle le deal qui sera créé à partir du lead devrait être clôturé. Au format ISO 8601 : YYYY-MM-DD. |
| `next_activity_id` | INTEGER | ID de la prochaine activité associée au lead |
| `add_time` | TIMESTAMP | Date et heure de création du lead. Au format ISO 8601 : YYYY-MM-DDTHH:MM:SSZ. |
| `update_time` (clé) | TIMESTAMP | Date et heure de la dernière mise à jour du lead. Au format ISO 8601 : YYYY-MM-DDTHH:MM:SSZ. |
| `visible_to` | JSON | Visible par |
| `cc_email` | STRING | Adresse e-mail en copie cachée (BCC) du lead |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `value_amount` | FLOAT | Montant de la valeur |

</details>

### Archived leads

Tous les leads archivés, entièrement rechargés à chaque exécution.

Table : `leads_archived` · Jointures : mêmes clés que leads : combinez les deux tables pour obtenir des taux de conversion des leads complets


<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | ID unique du lead au format UUID |
| `title` | STRING | Titre du lead |
| `owner_id` | INTEGER | ID de l'utilisateur propriétaire du lead |
| `creator_id` | INTEGER | ID de l'utilisateur qui a créé le lead |
| `label_ids` | STRING | ID des étiquettes de lead associées au lead |
| `person_id` | INTEGER | ID de la personne à laquelle ce lead est lié |
| `organization_id` | INTEGER | ID de l'organisation à laquelle ce lead est lié |
| `source_name` | STRING | Définit la provenance du lead. Vaut `API` si le lead a été créé via l'API publique et `Manually created` s'il a été créé manuellement dans l'interface. |
| `origin` | STRING | Manière dont ce lead a été créé. Le champ `origin` est défini par Pipedrive à la création du lead et ne peut pas être modifié. |
| `origin_id` | STRING | ID facultatif permettant de préciser l'origine du lead, par exemple quelle intégration API a créé ce lead. |
| `channel` | INTEGER | ID du canal marketing à partir duquel ce lead a été créé. Les canaux marketing reconnus peuvent être configurés dans vos <a href="https://app.pipedrive.com/settings/fields" target="_blank" rel="noopener noreferrer">Company settings</a>. |
| `channel_id` | STRING | ID facultatif permettant de préciser le canal marketing. |
| `source_deal_id` | INTEGER | ID du deal si le lead a été converti à partir d'un deal. |
| `is_archived` | BOOLEAN | Indicateur précisant si le lead est archivé ou non |
| `archive_reason` | STRING | Raison de l'archivage du lead. Effacée automatiquement lorsque le lead est désarchivé. |
| `was_seen` | BOOLEAN | Indicateur précisant si le lead a été vu par quelqu'un dans l'interface Pipedrive |
| `value_currency` | STRING | Devise de la valeur |
| `expected_close_date` | DATE | Date à laquelle le deal qui sera créé à partir du lead devrait être clôturé. Au format ISO 8601 : YYYY-MM-DD. |
| `next_activity_id` | INTEGER | ID de la prochaine activité associée au lead |
| `add_time` | TIMESTAMP | Date et heure de création du lead. Au format ISO 8601 : YYYY-MM-DDTHH:MM:SSZ. |
| `update_time` | TIMESTAMP | Date et heure de la dernière mise à jour du lead. Au format ISO 8601 : YYYY-MM-DDTHH:MM:SSZ. |
| `visible_to` | JSON | Visible par |
| `cc_email` | STRING | Adresse e-mail en copie cachée (BCC) du lead |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `value_amount` | FLOAT | Montant de la valeur |

</details>

### Lead labels

Toutes les étiquettes de lead, entièrement rechargées à chaque exécution. Jointure sur leads.label_ids.

Table : `lead_labels` · Jointures : `id` ∈ leads.label_ids


<details>
<summary>Colonnes</summary>

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | ID unique de l'étiquette de lead |
| `name` | STRING | Nom de l'étiquette de lead |
| `color` | STRING | Couleur de l'étiquette. Seul un sous-ensemble de couleurs peut être utilisé. |
| `add_time` | TIMESTAMP | Date et heure de création de l'étiquette de lead. Au format ISO 8601 : YYYY-MM-DDTHH:MM:SSZ. |
| `update_time` | TIMESTAMP | Date et heure de la dernière mise à jour de l'étiquette de lead. Au format ISO 8601 : YYYY-MM-DDTHH:MM:SSZ. |

</details>

***

## Contacts et activité

### Persons

Personnes (contacts) mises à jour chaque jour (une ligne par version, à dédupliquer sur id).

Table : `persons` · Jointures : `org_id` → organizations, `owner_id` → users

{% hint style="info" %}
Cette table peut contenir plusieurs lignes par enregistrement. Conservez la dernière ligne par `id` (`update_time` le plus récent) pour obtenir l'état actuel.
{% endhint %}

<details>
<summary>Colonnes</summary>

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | ID de la personne |
| `name` | STRING | Nom complet de la personne |
| `first_name` | STRING | Prénom de la personne |
| `last_name` | STRING | Nom de famille de la personne |
| `owner_id` | INTEGER | ID de l'utilisateur propriétaire de la personne |
| `org_id` | INTEGER | ID de l'organisation liée à la personne |
| `add_time` | TIMESTAMP | Date et heure de création de la personne |
| `update_time` (clé) | TIMESTAMP | Date et heure de dernière mise à jour de la personne |
| `emails` | JSON | Adresses e-mail de la personne |
| `phones` | JSON | Numéros de téléphone de la personne |
| `is_deleted` | BOOLEAN | Indique si la personne est supprimée ou non |
| `visible_to` | INTEGER | Visibilité de la personne |
| `label_ids` | JSON | ID des étiquettes attribuées à la personne |
| `picture_id` | INTEGER | ID de la photo associée à la personne |
| `postal_address_value` | STRING | Adresse complète de la personne |
| `postal_address_country` | STRING | Pays de la personne |
| `postal_address_admin_area_level_1` | STRING | Zone administrative de niveau 1 (par exemple l'État) de la personne |
| `postal_address_admin_area_level_2` | STRING | Zone administrative de niveau 2 (par exemple le comté) de la personne |
| `postal_address_locality` | STRING | Localité (par exemple la ville) de la personne |
| `postal_address_sublocality` | STRING | Sous-localité (par exemple le quartier) de la personne |
| `postal_address_route` | STRING | Voie (par exemple la rue) de la personne |
| `postal_address_street_number` | STRING | Numéro de rue de la personne |
| `postal_address_subpremise` | STRING | Complément d'adresse (par exemple numéro d'appartement ou de bureau) de la personne |
| `postal_address_postal_code` | STRING | Code postal de la personne |
| `notes` | STRING | Notes de synchronisation des contacts de la personne, 10 000 caractères maximum, incluses si la synchronisation des contacts est activée pour la société |
| `im` | JSON | Comptes de messagerie instantanée de la personne, inclus si la synchronisation des contacts est activée pour la société |
| `birthday` | STRING | Date d'anniversaire de la personne, incluse si la synchronisation des contacts est activée pour la société |
| `job_title` | STRING | Intitulé de poste de la personne, inclus si la synchronisation des contacts est activée pour la société |
| `track_open` | STRING | Consentement de la personne au suivi des ouvertures d'e-mails, inclus si le paramètre Email tracking consent est activé pour la société |
| `track_click` | STRING | Consentement de la personne au suivi des clics sur les liens des e-mails, inclus si le paramètre Email tracking consent est activé pour la société |
| `custom_fields` | JSON | Objet dont chaque clé représente un champ personnalisé. Tous les champs personnalisés sont référencés par des hachages de 40 caractères générés aléatoirement. Pour effacer la valeur d'un champ personnalisé, définissez-la sur `null`. |

</details>

### Organizations

Organisations mises à jour chaque jour (une ligne par version, à dédupliquer sur id).

Table : `organizations` · Jointures : `owner_id` → users

{% hint style="info" %}
Cette table peut contenir plusieurs lignes par enregistrement. Conservez la dernière ligne par `id` (`update_time` le plus récent) pour obtenir l'état actuel.
{% endhint %}

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | ID de l'organisation |
| `name` | STRING | Nom de l'organisation |
| `owner_id` | INTEGER | ID de l'utilisateur propriétaire de l'organisation |
| `add_time` | TIMESTAMP | Date et heure de création de l'organisation |
| `update_time` (clé) | TIMESTAMP | Date et heure de dernière mise à jour de l'organisation |
| `is_deleted` | BOOLEAN | Indique si l'organisation est supprimée ou non |
| `visible_to` | INTEGER | Visibilité de l'organisation |
| `address_value` | STRING | Adresse complète de l'organisation |
| `address_country` | STRING | Pays de l'organisation |
| `address_admin_area_level_1` | STRING | Zone administrative de niveau 1 (par exemple l'État) de l'organisation |
| `address_admin_area_level_2` | STRING | Zone administrative de niveau 2 (par exemple le comté) de l'organisation |
| `address_locality` | STRING | Localité (par exemple la ville) de l'organisation |
| `address_sublocality` | STRING | Sous-localité (par exemple le quartier) de l'organisation |
| `address_route` | STRING | Voie (par exemple la rue) de l'organisation |
| `address_street_number` | STRING | Numéro de rue de l'organisation |
| `address_subpremise` | STRING | Complément d'adresse (par exemple numéro d'appartement ou de bureau) de l'organisation |
| `address_postal_code` | STRING | Code postal de l'organisation |
| `label_ids` | JSON | ID des étiquettes attribuées à l'organisation |
| `website` | STRING | Site web de l'organisation |
| `linkedin` | STRING | URL du profil LinkedIn de l'organisation |
| `industry` | INTEGER | Secteur d'activité de l'organisation |
| `annual_revenue` | INTEGER | Chiffre d'affaires annuel de l'organisation |
| `custom_fields` | JSON | Objet dont chaque clé représente un champ personnalisé. Tous les champs personnalisés sont référencés par des hachages de 40 caractères générés aléatoirement. Pour effacer la valeur d'un champ personnalisé, définissez-la sur `null`. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `employee_count` | INTEGER | Nombre d'employés de l'organisation |

</details>

### Activities

Activités (appels, réunions, tâches…) mises à jour chaque jour (une ligne par version, à dédupliquer sur id).

Table : `activities` · Jointures : `deal_id` → deals, `lead_id` → leads, `person_id` → persons, `org_id` → organizations, `owner_id` → users, `type` → activity_types.key_string

{% hint style="info" %}
Cette table peut contenir plusieurs lignes par enregistrement. Conservez la dernière ligne par `id` (`update_time` le plus récent) pour obtenir l'état actuel.
{% endhint %}

<details>
<summary>Colonnes</summary>

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | ID de l'activité |
| `subject` | STRING | Objet de l'activité |
| `type` | STRING | Type de l'activité |
| `owner_id` | INTEGER | ID de l'utilisateur propriétaire de l'activité |
| `creator_user_id` | INTEGER | ID de l'utilisateur qui a créé l'activité |
| `is_deleted` | BOOLEAN | Indique si l'activité est supprimée ou non |
| `add_time` | TIMESTAMP | Date et heure de création de l'activité |
| `update_time` (clé) | TIMESTAMP | Date et heure de dernière mise à jour de l'activité |
| `deal_id` | INTEGER | ID du deal lié à l'activité |
| `lead_id` | STRING | ID du lead lié à l'activité |
| `person_id` | INTEGER | ID de la personne liée à l'activité |
| `org_id` | INTEGER | ID de l'organisation liée à l'activité |
| `project_id` | INTEGER | ID du projet lié à l'activité |
| `due_date` | STRING | Date d'échéance de l'activité |
| `due_time` | TIMESTAMP | Heure d'échéance de l'activité |
| `duration` | STRING | Durée de l'activité |
| `busy` | BOOLEAN | Indique si l'activité marque ou non la personne assignée comme occupée dans son calendrier |
| `done` | BOOLEAN | Indique si l'activité est marquée comme terminée ou non |
| `marked_as_done_time` | TIMESTAMP | Date et heure auxquelles l'activité a été marquée comme terminée |
| `location_value` | STRING | Adresse complète de l'activité |
| `location_country` | STRING | Pays de l'activité |
| `location_admin_area_level_1` | STRING | Zone administrative de niveau 1 (par exemple l'État) de l'activité |
| `location_admin_area_level_2` | STRING | Zone administrative de niveau 2 (par exemple le comté) de l'activité |
| `location_locality` | STRING | Localité (par exemple la ville) de l'activité |
| `location_sublocality` | STRING | Sous-localité (par exemple le quartier) de l'activité |
| `location_route` | STRING | Voie (par exemple la rue) de l'activité |
| `location_street_number` | STRING | Numéro de rue de l'activité |
| `location_subpremise` | STRING | Complément d'adresse (par exemple numéro d'appartement ou de bureau) de l'activité |
| `location_postal_code` | STRING | Code postal de l'activité |
| `participants` | JSON | Participants de l'activité |
| `attendees` | JSON | Invités de l'activité |
| `conference_meeting_client` | STRING | Client utilisé pour la visioconférence |
| `conference_meeting_url` | STRING | URL de la visioconférence |
| `conference_meeting_id` | STRING | ID de la visioconférence |
| `public_description` | STRING | Description publique de l'activité |
| `priority` | INTEGER | Priorité de l'activité. Peut être associée à une chaîne précise via l'API activityFields. |
| `outcome` | INTEGER | ID du résultat (Outcome) de l'activité. Les valeurs d'Outcome disponibles dépendent du type d'activité et peuvent être récupérées via l'Activity Fields API. |
| `note` | STRING | Note de l'activité |
| `custom_fields` | JSON | Objet dont chaque clé représente un champ personnalisé. Tous les champs personnalisés sont référencés par des hachages de 40 caractères générés aléatoirement. Pour effacer la valeur d'un champ personnalisé, définissez-la sur `null`. |

</details>

### Activity types

Tous les types d'activité, entièrement rechargés à chaque exécution.

Table : `activity_types` · Jointures : `key_string` ← activities.type


<details>
<summary>Colonnes</summary>

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | ID du type d'activité |
| `name` | STRING | Nom du type d'activité |
| `icon_key` | STRING | Icône à utiliser pour représenter ce type d'activité |
| `color` | STRING | Couleur attribuée au type d'activité, au format HEX à 6 caractères (par exemple `FFFFFF` pour le blanc, `000000` pour le noir) |
| `order_nr` | INTEGER | Numéro d'ordre du type d'activité. Les numéros d'ordre servent à ordonner les types dans les listes de sélection de types d'activité. |
| `key_string` | STRING | Chaîne générée par l'API à la création, à partir du nom donné au type d'activité |
| `active_flag` | BOOLEAN | Indicateur d'activation du type d'activité |
| `is_custom_flag` | BOOLEAN | Indique si le type d'activité est personnalisé ou non |
| `add_time` | TIMESTAMP | Date de création du type d'activité |
| `update_time` | TIMESTAMP | Date de mise à jour du type d'activité |

</details>

### Users

Tous les utilisateurs de la société Pipedrive, entièrement rechargés à chaque exécution.

Table : `users` · Jointures : `id` ← `owner_id` de deals, leads, activities, persons, organizations, products


<details>
<summary>Colonnes</summary>

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | ID de l'utilisateur |
| `name` | STRING | Nom de l'utilisateur |
| `default_currency` | STRING | Devise par défaut de l'utilisateur |
| `locale` | STRING | Paramètres régionaux de l'utilisateur |
| `lang` | INTEGER | ID de la langue de l'utilisateur |
| `email` | STRING | Adresse e-mail de l'utilisateur |
| `phone` | STRING | Téléphone de l'utilisateur |
| `activated` | BOOLEAN | Booléen indiquant si l'utilisateur est activé |
| `last_login` | STRING | Date et heure de la dernière connexion de l'utilisateur. Format : YYYY-MM-DD HH:MM:SS |
| `created` | STRING | Date et heure de création de l'utilisateur. Format : YYYY-MM-DD HH:MM:SS |
| `modified` | STRING | Date et heure de la dernière modification de l'utilisateur. Format : YYYY-MM-DD HH:MM:SS |
| `has_created_company` | BOOLEAN | Booléen indiquant si l'utilisateur a créé une société |
| `access` | JSON | Accès |
| `active_flag` | BOOLEAN | Booléen indiquant si l'utilisateur est activé |
| `timezone_name` | STRING | Nom du fuseau horaire de l'utilisateur |
| `timezone_offset` | STRING | Décalage du fuseau horaire de l'utilisateur |
| `role_id` | INTEGER | ID du rôle de l'utilisateur |
| `icon_url` | STRING | URL de l'icône de l'utilisateur |
| `is_you` | BOOLEAN | Booléen indiquant si l'utilisateur demandé est celui qui est connecté (dans ce cas, toujours vrai) |
| `is_deleted` | BOOLEAN | Booléen indiquant si l'utilisateur est supprimé de la société |

</details>

***

## Projets

### Projects

Tous les projets, entièrement rechargés à chaque exécution. Peut nécessiter une offre Pipedrive supérieure.

Table : `projects` · Jointures : `deal_ids` → deals (tableau JSON)


{% hint style="warning" %}
Ce rapport dépend de votre offre Pipedrive. Si votre offre ne l'inclut pas, la synchronisation affiche un avertissement et les autres rapports sont tout de même chargés.
{% endhint %}

<details>
<summary>Colonnes</summary>

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | ID du projet |
| `title` | STRING | Titre du projet |
| `description` | STRING | Description du projet |
| `status` | STRING | Statut du projet |
| `board_id` | INTEGER | ID du tableau auquel ce projet est associé |
| `phase_id` | INTEGER | ID de la phase à laquelle ce projet est associé |
| `owner_id` | INTEGER | ID de l'utilisateur propriétaire du projet |
| `start_date` | DATE | Date de début du projet. Format : YYYY-MM-DD |
| `end_date` | DATE | Date de fin du projet. Format : YYYY-MM-DD |
| `deal_ids` | JSON | Tableau des ID des deals auxquels ce projet est associé |
| `person_ids` | JSON | Tableau des ID des personnes auxquelles ce projet est associé |
| `org_ids` | JSON | Tableau des ID des organisations auxquelles ce projet est associé |
| `label_ids` | JSON | Tableau des ID des étiquettes de ce projet |
| `health_status` | INTEGER | État de santé du projet |
| `add_time` | TIMESTAMP | Date et heure de création du projet, au format ISO 8601 |
| `update_time` | TIMESTAMP | Date et heure de dernière mise à jour du projet, au format ISO 8601 |
| `status_change_time` | TIMESTAMP | Date et heure du dernier changement de statut du projet, au format ISO 8601 |
| `archive_time` | TIMESTAMP | Date et heure d'archivage du projet, au format ISO 8601. Si le projet n'est pas archivé, ce champ est nul. |
| `custom_fields` | JSON | Objet dont chaque clé représente un champ personnalisé. Tous les champs personnalisés sont référencés par des hachages de 40 caractères générés aléatoirement. Pour effacer la valeur d'un champ personnalisé, définissez-la sur `null`. |

</details>

### Archived projects

Tous les projets archivés, entièrement rechargés à chaque exécution (le point d'entrée des projets ne renvoie que les projets non archivés). Peut nécessiter une offre Pipedrive supérieure.

Table : `projects_archived` · Jointures : mêmes clés que projects


{% hint style="warning" %}
Ce rapport dépend de votre offre Pipedrive. Si votre offre ne l'inclut pas, la synchronisation affiche un avertissement et les autres rapports sont tout de même chargés.
{% endhint %}

<details>
<summary>Colonnes</summary>

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | ID du projet |
| `title` | STRING | Titre du projet |
| `description` | STRING | Description du projet |
| `status` | STRING | Statut du projet |
| `board_id` | INTEGER | ID du tableau auquel ce projet est associé |
| `phase_id` | INTEGER | ID de la phase à laquelle ce projet est associé |
| `owner_id` | INTEGER | ID de l'utilisateur propriétaire du projet |
| `start_date` | DATE | Date de début du projet. Format : YYYY-MM-DD |
| `end_date` | DATE | Date de fin du projet. Format : YYYY-MM-DD |
| `deal_ids` | JSON | Tableau des ID des deals auxquels ce projet est associé |
| `person_ids` | JSON | Tableau des ID des personnes auxquelles ce projet est associé |
| `org_ids` | JSON | Tableau des ID des organisations auxquelles ce projet est associé |
| `label_ids` | JSON | Tableau des ID des étiquettes de ce projet |
| `health_status` | INTEGER | État de santé du projet |
| `add_time` | TIMESTAMP | Date et heure de création du projet, au format ISO 8601 |
| `update_time` | TIMESTAMP | Date et heure de dernière mise à jour du projet, au format ISO 8601 |
| `status_change_time` | TIMESTAMP | Date et heure du dernier changement de statut du projet, au format ISO 8601 |
| `archive_time` | TIMESTAMP | Date et heure d'archivage du projet, au format ISO 8601. Si le projet n'est pas archivé, ce champ est nul. |
| `custom_fields` | JSON | Objet dont chaque clé représente un champ personnalisé. Tous les champs personnalisés sont référencés par des hachages de 40 caractères générés aléatoirement. Pour effacer la valeur d'un champ personnalisé, définissez-la sur `null`. |

</details>

***

## Champs personnalisés

### Custom fields

Définitions des champs personnalisés de chaque entité (deals, personnes, organisations, produits, activités, leads), entièrement rechargées à chaque exécution.

Table : `custom_fields` · Jointures : `entity` + `field_code` = clé dans la colonne JSON `custom_fields` de chaque table d'entité


<details>
<summary>Colonnes</summary>

| Colonne | Type | Description |
|---|---|---|
| `entity` (clé) | STRING | Entité à laquelle appartient le champ personnalisé (deal, person, organization, product, activity, lead) |
| `field_name` | STRING | Nom d'affichage ou libellé du champ |
| `field_code` (clé) | STRING | Identifiant unique du champ (hachage de 40 caractères pour les champs personnalisés) |
| `description` | STRING | Description du champ |
| `field_type` | STRING | Type du champ |
| `options` | JSON | Tableau des options disponibles pour les champs enum/set, nul pour les autres types de champ |
| `subfields` | JSON | Tableau des sous-champs pour les types de champ complexes (address, monetary), nul pour les types de champ simples |
| `is_custom_field` | BOOLEAN | Indique s'il s'agit d'un champ personnalisé créé par un utilisateur |
| `is_optional_response_field` | BOOLEAN | Indique si ce champ n'est pas renvoyé par défaut dans les réponses des entités |
| `ui_visibility_add_visible_flag` | BOOLEAN | Indique si le champ est affiché dans la fenêtre d'ajout |
| `ui_visibility_details_visible_flag` | BOOLEAN | Indique si le champ est affiché dans la vue détaillée |
| `ui_visibility_projects_detail_visible_flag` | BOOLEAN | Indique si le champ est affiché dans la vue détaillée des projets |
| `ui_visibility_show_in_pipelines_show_in_all` | BOOLEAN | Indique si le champ est affiché dans tous les pipelines |
| `ui_visibility_show_in_pipelines_pipeline_ids` | JSON | ID des pipelines dans lesquels le champ est affiché (si show_in_all vaut false) |
| `important_fields_enabled` | BOOLEAN | Indique si le champ est marqué comme important |
| `important_fields_stage_ids` | JSON | Tableau des ID des étapes pour lesquelles le champ est important |
| `required_fields_enabled` | BOOLEAN | Indique si le champ est obligatoire |
| `required_fields_stage_ids` | JSON | Tableau des ID des étapes pour lesquelles le champ est obligatoire |
| `required_fields_statuses` | JSON | Exigences de statut propres à chaque pipeline, associant l'ID du pipeline à un tableau de statuts |
| `ui_visibility_show_in_add_deal_dialog_show` | BOOLEAN | Indique si le champ est affiché dans la fenêtre d'ajout d'un deal |
| `ui_visibility_show_in_add_deal_dialog_order` | INTEGER | Ordre d'affichage dans la fenêtre d'ajout d'un deal (nul s'il n'est pas affiché) |
| `ui_visibility_org_detail_visible_flag` | BOOLEAN | Indique si le champ est affiché dans la vue détaillée de l'organisation |
| `ui_visibility_person_detail_visible_flag` | BOOLEAN | Indique si le champ est affiché dans la vue détaillée de la personne |
| `ui_visibility_deal_detail_visible_flag` | BOOLEAN | Indique si le champ est affiché dans la vue détaillée du deal |
| `ui_visibility_show_in_add_person_dialog_show` | BOOLEAN | Indique si le champ est affiché dans la fenêtre d'ajout d'une personne |
| `ui_visibility_show_in_add_person_dialog_order` | INTEGER | Ordre d'affichage dans la fenêtre d'ajout d'une personne (nul s'il n'est pas affiché) |
| `ui_visibility_show_in_activity_types_show_in_all` | BOOLEAN | Indique si le champ est disponible pour tous les types d'activité, y compris ceux créés ultérieurement |
| `ui_visibility_show_in_activity_types_activity_type_ids` | JSON | ID des types d'activité pour lesquels le champ est disponible. Présent uniquement lorsque `show_in_all` vaut `false`. |
| `required_on_creation_required_in_all` | BOOLEAN | Indique si le champ est obligatoire pour tous les types d'activité |
| `required_on_creation_activity_type_ids` | JSON | ID des types d'activité pour lesquels le champ est obligatoire |
| `required_on_completion_required_in_all` | BOOLEAN | Indique si le champ est obligatoire pour tous les types d'activité |
| `required_on_completion_activity_type_ids` | JSON | ID des types d'activité pour lesquels le champ est obligatoire |
| `id` | INTEGER | ID du champ. La valeur est `null` pour les sous-champs. |
| `key` | STRING | Clé du champ. Pour les champs personnalisés, elle est générée à la création. |
| `name` | STRING | Nom du champ |
| `order_nr` | INTEGER | Numéro d'ordre du champ |
| `add_time` | TIMESTAMP | Date de création du champ |
| `update_time` | TIMESTAMP | Date de mise à jour du champ |
| `last_updated_by_user_id` | INTEGER | ID de l'utilisateur qui a créé ou mis à jour le champ en dernier, applicable uniquement aux champs personnalisés |
| `created_by_user_id` | INTEGER | ID de l'utilisateur qui a créé le champ |
| `active_flag` | BOOLEAN | Indicateur d'activation du champ |
| `edit_flag` | BOOLEAN | Indicateur de modification du champ |
| `index_visible_flag` | BOOLEAN | Non utilisé |
| `details_visible_flag` | BOOLEAN | Non utilisé |
| `add_visible_flag` | BOOLEAN | Non utilisé |
| `important_flag` | BOOLEAN | Non utilisé |
| `bulk_edit_allowed` | BOOLEAN | Indique si le champ d'un élément peut être modifié en masse ou non |
| `searchable_flag` | BOOLEAN | Indique si les éléments peuvent être recherchés par ce champ ou non |
| `filtering_allowed` | BOOLEAN | Indique si les éléments peuvent être filtrés par ce champ ou non |
| `sortable_flag` | BOOLEAN | Indique si les éléments peuvent être triés par ce champ ou non |
| `mandatory_flag` | BOOLEAN | Indique si le champ est obligatoire ou non |
| `options_deleted` | JSON | Options supprimées du champ. Présent uniquement lorsqu'il existe au moins 1 option supprimée. |
| `is_subfield` | BOOLEAN | Indique si le champ est un sous-champ d'un autre champ ou non. Présent uniquement si le champ est un sous-champ. |

</details>

***

## Planification

| Paramètre | Valeur par défaut | Options |
|---|---|---|
| **Fréquence** | Quotidienne | Quotidienne, hebdomadaire |
| **Heure de synchronisation** | 3 h 00 | - |
| **Fenêtre de rattrapage** | 5 jours | 1, 3, 5 jours |
| **Chargement de l'historique** | - | 3, 6 ou 12 mois, ou dates personnalisées (jusqu'à 1 095 jours) |

{% hint style="info" %}
**Pas de synchronisation infrajournalière.** Pipedrive ne documente pas le moment où les données d'une journée sont disponibles dans l'API. QUANTI: propose donc uniquement des synchronisations quotidiennes et hebdomadaires.

{% endhint %}

***

## Non chargé

Ces listes Pipedrive ne sont volontairement pas chargées :

* **Notes** : texte libre sans métriques, susceptible de contenir des données personnelles. Suivez l'engagement commercial avec **Activities**.
* **Devises, sources de leads, champs de notes** : l'information figure déjà dans d'autres tables (`deals.currency`, `leads.source_name`).
* **Réunions** : Pipedrive n'a pas de point d'entrée pour les lire.
* **Relations entre organisations, rôles** : un appel API par enregistrement, rarement utilisés en analyse.
* **Jeux d'autorisations, facturation, webhooks** : configuration du compte, pas des données de vente.
* **Journaux d'appels, boîte mail, objectifs** : Pipedrive ne renvoie que les données du propriétaire du jeton, pas celles de toute la société.
* **Historique des deals (flow, changelog)** : un appel API par deal, ce qui épuiserait votre quota d'API Pipedrive.

***

## Dépannage

**L'onglet API est absent dans Pipedrive** : votre jeu d'autorisations ne permet pas d'accéder au jeton d'API. Demandez à un administrateur Pipedrive de l'activer.

**Certains enregistrements sont manquants** : le jeton détermine ce qui est synchronisé. Vérifiez dans Pipedrive que l'utilisateur du jeton a accès aux enregistrements attendus.

**Un rapport affiche un avertissement lié à l'offre** : votre offre Pipedrive n'inclut pas ce rapport (les échéances nécessitent l'offre Growth ou supérieure). Les autres rapports sont chargés normalement.

**Erreurs 429 ou synchronisations lentes** : Pipedrive limite l'utilisation de l'API par société et par jour, limite partagée avec vos autres intégrations. QUANTI: attend puis réessaie automatiquement.
