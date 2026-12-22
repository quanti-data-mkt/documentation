---
description: Recevez les événements de votre CRM HubSpot dans votre data warehouse en temps réel, une table par objet.
---

# HubSpot webhooks

Les **HubSpot webhooks** envoient les événements de votre CRM (fiches créées, modifiées, supprimées, fusionnées, associées) vers votre data warehouse au moment où ils se produisent, une table par type d'objet.

{% hint style="warning" %}
Un webhook ne transporte que ce qui se passe **après** sa création, et plus rien une fois que le fournisseur cesse de renvoyer un événement. Pour l'historique et le rapprochement, utilisez en parallèle le connecteur [HubSpot](../sales-analytics-connectors/hubspot.md).
{% endhint %}

***

## Fonctionnement

* HubSpot envoie les webhooks depuis une **application** : vous créez une application privée dans votre compte HubSpot et vous lui donnez **une seule** URL cible pour tous ses événements.
* QUANTI: écrit chaque événement dans la table de son objet (contacts, deals…), d'après son `subscriptionType`. HubSpot envoie les événements par lots de 100 au maximum : chaque événement correspond à une ligne.
* HubSpot signe chaque requête avec le **client secret** de l'application. Grâce à lui, QUANTI: vérifie que chaque requête provient bien de votre application.
* Un événement est une notification, pas la fiche : un changement de propriété transporte le nom de la propriété et sa nouvelle valeur, pas la fiche entière.

***

## Configuration

{% stepper %}
{% step %}
### Dans QUANTI:, créez le webhook

Dans **Connect › Real time**, choisissez **HubSpot webhooks**. Donnez-lui un nom et un dataset, puis choisissez les objets qui vous intéressent. Copiez l'URL affichée sur les cartes : elle est la même pour tous les objets.
{% endstep %}

{% step %}
### Définissez l'URL cible dans HubSpot

Dans HubSpot, les webhooks se créent dans **Automation › Workflows** :

* **Target URL** : l'URL copiée depuis QUANTI: ;
* **Subscriptions** : les événements des objets activés dans QUANTI: (par exemple `contact.creation`, `contact.propertyChange` avec les propriétés à suivre, `deal.creation`).
{% endstep %}

{% step %}
### Collez le client secret

Dans l'onglet **Auth** de l'application privée, copiez le **client secret** et collez-le dans l'onglet **Security** du webhook QUANTI:.
{% endstep %}
{% endstepper %}

{% hint style="warning" %}
Les webhooks dans les workflows HubSpot ne sont disponibles qu'avec certaines offres HubSpot (**Data Hub Professional ou Enterprise**). Si **Automation › Workflows** affiche une page de mise à niveau, votre offre ne les inclut pas.
{% endhint %}

{% hint style="info" %}
QUANTI: vérifie chaque événement en mode **observe** : un événement dont la signature est absente ou erronée est tout de même écrit, et signalé de notre côté. Une clé mal saisie ne vous fait jamais perdre d'événements, et le fournisseur ne désactive jamais votre webhook pour cette raison.
{% endhint %}

{% hint style="warning" %}
Les applications privées créées avec les **projects** HubSpot utilisent des abonnements génériques (`object.creation` avec un identifiant de type d'objet). Ils ne sont pas encore pris en charge : utilisez des abonnements par objet (`contact.creation`, `deal.propertyChange`…).
{% endhint %}

***

## Tables

| Table | Objet | Événements |
|---|---|---|
| `contact_events` | Contacts | `contact.*` |
| `company_events` | Companies | `company.*` |
| `deal_events` | Deals | `deal.*` |
| `ticket_events` | Tickets | `ticket.*` |
| `product_events` | Products | `product.*` |
| `line_item_events` | Line items | `line_item.*` |
| `conversation_events` | Conversations | `conversation.*` |

### Colonnes de toutes les tables

Toutes les tables ci-dessus partagent ces colonnes.

| Colonne | Type | Description |
|---|---|---|
| `subscription_type` | STRING | Événement HubSpot : <object>.creation, .propertyChange, .deletion, .merge, .associationChange, .restore, .privacyDeletion. |
| `object_id` | INTEGER | Identifiant de la fiche HubSpot concernée par l'événement. |
| `property_name` | STRING | Propriété qui a changé (événements propertyChange). |
| `property_value` | STRING | Nouvelle valeur de la propriété, sous forme de texte (événements propertyChange). |
| `change_source` | STRING | Origine du changement : CRM_UI, API, WORKFLOWS, IMPORT… |
| `change_flag` | STRING |  |
| `occurred_at` | TIMESTAMP | Moment où l'événement s'est produit, en UTC. |
| `event_id` | INTEGER | Identifiant de l'événement. HubSpot ne garantit pas son unicité : dédupliquez sur event_id + occurred_at. |
| `subscription_id` | INTEGER |  |
| `portal_id` | INTEGER | Identifiant du compte HubSpot. |
| `app_id` | INTEGER |  |
| `attempt_number` | INTEGER | Tentative de livraison, à partir de 0. Au-dessus de 0, le même événement peut déjà se trouver dans la table. |
| `primary_object_id` | INTEGER | Événements de fusion : la fiche conservée. |
| `new_object_id` | INTEGER | Événements de fusion : la fiche issue de la fusion. |
| `number_of_properties_moved` | INTEGER |  |
| `association_type` | STRING |  |
| `from_object_id` | INTEGER |  |
| `to_object_id` | INTEGER |  |
| `association_removed` | BOOLEAN |  |
| `is_primary_association` | BOOLEAN |  |
| `message_id` | STRING | Conversations : identifiant du nouveau message. |
| `message_type` | STRING |  |
| `source_id` | STRING |  |
| `_raw` | STRING | Corps JSON complet de l'événement, tel que reçu. |
| `_quanti_date` | DATE | Jour de réception de l'événement (partition). |
| `_quanti_loaded_at` | TIMESTAMP | Moment où l'événement a été écrit. |

### Lire `_raw`

Chaque table possède une colonne `_raw` qui contient l'événement exactement tel que le fournisseur l'a envoyé. Elle contient ce que les colonnes typées laissent de côté : les listes, les objets imbriqués et les champs qu'un fournisseur ajoute dans une nouvelle version. Lisez-la avec les fonctions JSON de votre data warehouse :

```sql
-- BigQuery
SELECT JSON_VALUE(_raw, '$.some.field') AS some_field
FROM `your_dataset.your_table`
WHERE _quanti_date >= '2026-01-01'

-- Snowflake
SELECT PARSE_JSON(_raw):some.field::STRING AS some_field
FROM your_schema.your_table
```


***

## Doublons

HubSpot renvoie un événement jusqu'à obtenir une réponse (jusqu'à 10 fois sur 24 heures), et son `eventId` n'est pas garanti unique. Dédupliquez sur `event_id` et `occurred_at` :

```sql
SELECT * FROM `your_dataset.contact_events`
WHERE _quanti_date >= '2026-01-01'
QUALIFY ROW_NUMBER() OVER (PARTITION BY event_id, occurred_at ORDER BY _quanti_loaded_at) = 1
```
