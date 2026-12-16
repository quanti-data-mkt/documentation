---
description: Recevez vos événements e-mail et SMS Brevo dans votre data warehouse en temps réel.
---

# Brevo webhooks

Les **Brevo webhooks** envoient vos événements e-mail et SMS (livraisons, ouvertures, clics, rebonds, désabonnements, modifications de contacts) vers votre data warehouse au moment où ils se produisent, avec une table par type d'événement.

{% hint style="warning" %}
Un webhook ne transporte que ce qui se passe **après** sa création, et plus rien une fois que le fournisseur cesse de renvoyer un événement. Pour l'historique et le rapprochement, utilisez en parallèle le connecteur [Brevo](../marketing-connectors/brevo.md).
{% endhint %}

***

## Fonctionnement

* Un seul webhook QUANTI: couvre votre compte Brevo. Vous activez les tables souhaitées dans l'onglet **Reports**.
* Brevo propose un type de webhook par canal (transactionnel ou marketing, e-mail ou SMS). Chacun a **sa propre URL** dans QUANTI:, affichée sur les cartes de ses tables.
* Les événements de campagnes e-mail et les modifications de contacts proviennent du **même** webhook marketing Brevo : ils partagent une URL, et QUANTI: écrit chaque événement dans sa table d'après son champ `event`.
* Brevo ne signe pas ses webhooks. QUANTI: génère un **jeton d'authentification** que Brevo renvoie avec chaque événement.

***

## Configuration

{% stepper %}
{% step %}
### Dans QUANTI:, créez le webhook

Dans **Connect › Real time**, choisissez **Brevo webhooks**. Donnez-lui un nom et un dataset, puis sélectionnez les tables souhaitées. QUANTI: génère le jeton d'authentification à la création.
{% endstep %}

{% step %}
### Copiez le jeton

Ouvrez l'onglet **Security** du webhook QUANTI: et copiez le jeton.
{% endstep %}

{% step %}
### Créez un webhook Brevo par URL

Créez un webhook Brevo pour chaque URL affichée sur vos tables actives. Chaque webhook Brevo couvre une catégorie d'événements :

| Table | Catégorie d'événements Brevo | Suffixe d'URL |
|---|---|---|
| `transactional_email_events` | Transactional email | `/transactional-email` |
| `campaign_email_events` | Marketing email | `/marketing` |
| `contact_events` | Marketing email (les événements de contact y sont listés) | `/marketing` |
| `transactional_sms_events` | Transactional SMS | `/transactional-sms` |
| `campaign_sms_events` | Marketing SMS | `/marketing-sms` |

Pour chaque URL :

1. Dans Brevo, cliquez sur le **nom de votre compte** (en bas à gauche), puis sur **Integrations › Webhooks**.
2. Cliquez sur **Add webhook**, sélectionnez **Outbound webhook**, puis cliquez sur **Add webhook**.
3. Saisissez un nom (par exemple `QUANTI: transactional email`) et cliquez sur **Continue**.
4. Collez l'URL QUANTI: de la table.
5. Sous **Authentication**, sélectionnez **Token** et collez le jeton QUANTI: que vous avez copié.
6. Dans la stratégie d'envoi, sélectionnez **Send one at a time**, puis cliquez sur **Continue**.
7. Sélectionnez la **catégorie d'événements** indiquée dans le tableau ci-dessus. Tous ses événements sont activés par défaut : désactivez ceux dont vous ne voulez pas.
8. (Facultatif) Cliquez sur le **⋯** à côté d'un événement et choisissez **Send test request** pour vérifier qu'il arrive.
9. Cliquez sur **Activate webhook**.

{% hint style="warning" %}
QUANTI: n'accepte pas les événements envoyés par lots. Ne sélectionnez pas **Send by batch** : conservez **Send one at a time**.
{% endhint %}

{% hint style="info" %}
`campaign_email_events` et `contact_events` partagent l'URL `/marketing` : un seul webhook Brevo sur la catégorie **Marketing email** alimente les deux. Un événement dont la table n'est pas activée dans QUANTI: (par exemple une modification de contact alors que seule `campaign_email_events` est active) est acquitté mais n'est pas écrit. Activez la table dans l'onglet Reports pour commencer à le recevoir.
{% endhint %}
{% endstep %}
{% endstepper %}

{% hint style="info" %}
QUANTI: vérifie le jeton en mode **observe** : un événement sans jeton, ou avec un jeton erroné, est tout de même écrit et signalé de notre côté. Un webhook créé sans le jeton continue de fonctionner ; vous pouvez l'ajouter plus tard en modifiant le webhook dans **Integrations › Webhooks**, ou via l'API Brevo (`auth` du webhook).
{% endhint %}

***

## Tables

| Table | Événements | Suffixe d'URL |
|---|---|---|
| `transactional_email_events` | `transactional_email` | `/transactional-email` |
| `campaign_email_events` | `delivered`, `opened`, `click`, `proxy_open`, `unique_opened`, `hard_bounce`, `hardBounce`, `soft_bounce`, `softBounce`, `spam`, `unsubscribe`, `unsubscribed` | `/marketing` |
| `contact_events` | `list_addition`, `listAddition`, `contact_updated`, `contactUpdated`, `contact_deleted`, `contactDeleted` | `/marketing` |
| `transactional_sms_events` | `transactional_sms` | `/transactional-sms` |
| `campaign_sms_events` | `campaign_sms` | `/marketing-sms` |

### Colonnes de `transactional_email_events`

| Colonne | Type | Description |
|---|---|---|
| `event` | STRING | Événement côté Brevo, tel qu'envoyé dans le champ `event` (delivered, opened, click, hard_bounce…). |
| `email` | STRING | Adresse e-mail du destinataire. |
| `id` | INTEGER | Identifiant du webhook Brevo qui a envoyé l'événement. |
| `message_id` | STRING | Identifiant du message e-mail, commun à tous les événements d'un même e-mail. |
| `subject` | STRING |  |
| `tag` | STRING | Premier tag de l'e-mail. Tous les tags sont dans _raw (tags). |
| `template_id` | INTEGER | Identifiant du modèle Brevo utilisé, lorsqu'il y en a un. |
| `contact_id` | INTEGER | Identifiant du contact Brevo. |
| `link` | STRING | Lien cliqué (événements click). |
| `reason` | STRING | Motif du rebond, du report ou du blocage. |
| `sending_ip` | STRING |  |
| `user_agent` | STRING |  |
| `device_used` | STRING |  |
| `mirror_link` | STRING |  |
| `source` | STRING | Origine de l'e-mail : api, automation… |
| `workflow_id` | STRING | Workflow d'automatisation, lorsque source vaut automation. |
| `step_id` | STRING | Étape d'automatisation, lorsque source vaut automation. |
| `x_mailin_custom` | STRING | En-tête personnalisé défini à l'envoi de l'e-mail. |
| `event_at` | TIMESTAMP | Moment où l'événement s'est produit, en UTC (d'après ts_event). |
| `ts_epoch` | INTEGER | Heure de l'événement en millisecondes, telle qu'envoyée par Brevo. |
| `date` | STRING | Date de l'événement telle qu'envoyée par Brevo (texte, fuseau horaire du compte). |
| `_raw` | STRING | Corps JSON complet de l'événement, tel que reçu. |
| `_quanti_date` | DATE | Jour de réception de l'événement (partition). |
| `_quanti_loaded_at` | TIMESTAMP | Moment où l'événement a été écrit. |

### Colonnes de `campaign_email_events`

| Colonne | Type | Description |
|---|---|---|
| `event` | STRING | Événement côté Brevo, tel qu'envoyé dans le champ `event` (delivered, opened, click, hard_bounce…). |
| `email` | STRING |  |
| `id` | INTEGER | Identifiant du webhook Brevo qui a envoyé l'événement. |
| `camp_id` | INTEGER | Identifiant de la campagne e-mail. |
| `campaign_name` | STRING |  |
| `tag` | STRING |  |
| `url` | STRING | Lien cliqué (événements click). |
| `reason` | STRING |  |
| `sending_ip` | STRING |  |
| `sent_at` | TIMESTAMP | Moment où la campagne a été envoyée, en UTC. |
| `event_at` | TIMESTAMP | Moment où l'événement s'est produit, en UTC (d'après ts_event). |
| `date_sent` | STRING |  |
| `date_event` | STRING |  |
| `_raw` | STRING | Corps JSON complet de l'événement, tel que reçu. |
| `_quanti_date` | DATE | Jour de réception de l'événement (partition). |
| `_quanti_loaded_at` | TIMESTAMP | Moment où l'événement a été écrit. |

### Colonnes de `contact_events`

Les listes d'ajout et les attributs mis à jour se trouvent dans `_raw` (`list_id`, `content`).

| Colonne | Type | Description |
|---|---|---|
| `event` | STRING | list_addition, contact_updated ou contact_deleted. |
| `email` | STRING |  |
| `id` | INTEGER | Identifiant du webhook Brevo qui a envoyé l'événement. |
| `key` | STRING |  |
| `api_key_name` | STRING | Clé API à l'origine de la modification, vide lorsqu'elle est faite dans Brevo. |
| `event_at` | TIMESTAMP | Moment où la modification s'est produite, en UTC (d'après ts). Les listes et les attributs mis à jour sont dans _raw. |
| `date` | STRING |  |
| `_raw` | STRING | Corps JSON complet de l'événement, tel que reçu. |
| `_quanti_date` | DATE | Jour de réception de l'événement (partition). |
| `_quanti_loaded_at` | TIMESTAMP | Moment où l'événement a été écrit. |

### Colonnes des tables SMS

Tables : `transactional_sms_events`, `campaign_sms_events`.

| Colonne | Type | Description |
|---|---|---|
| `msg_status` | STRING | Événement SMS : sent, delivered, replied, soft_bounce, hard_bounce, subscribe, unsubscribed, skip… |
| `id` | STRING |  |
| `to` | STRING | Numéro de téléphone du destinataire. |
| `message_id` | STRING |  |
| `status` | STRING |  |
| `description` | STRING |  |
| `type` | STRING |  |
| `tag` | STRING |  |
| `campaign_id` | STRING |  |
| `sms_count` | INTEGER |  |
| `credits_used` | NUMERIC |  |
| `remaining_credit` | NUMERIC |  |
| `reply` | STRING | Texte de la réponse (événements replied). |
| `error_code` | STRING |  |
| `bounce_type` | STRING |  |
| `event_at` | TIMESTAMP | Moment où l'événement s'est produit, en UTC (d'après ts_event). |
| `date` | STRING |  |
| `_raw` | STRING | Corps JSON complet de l'événement, tel que reçu. |
| `_quanti_date` | DATE | Jour de réception de l'événement (partition). |
| `_quanti_loaded_at` | TIMESTAMP | Moment où l'événement a été écrit. |

### Lire `_raw`

Chaque table comporte une colonne `_raw` contenant l'événement exactement tel que le fournisseur l'a envoyé. Elle contient ce que les colonnes typées laissent de côté : les listes, les objets imbriqués et les champs qu'un fournisseur ajoute dans une nouvelle version. Lisez-la avec les fonctions JSON de votre data warehouse :

```sql
-- BigQuery
SELECT JSON_VALUE(_raw, '$.some.field') AS some_field
FROM `your_dataset.your_table`
WHERE _quanti_date >= '2026-01-01'

-- Snowflake
SELECT PARSE_JSON(_raw):some.field::STRING AS some_field
FROM your_schema.your_table
```
