---
description: 'Envoyez des événements server-side de QUANTI: vers Google Analytics 4 en suivant notre guide de configuration'
---

# Google Analytics 4 (Reverse)

{% hint style="info" %}
**Connecteur reverse** : ce connecteur envoie des événements **depuis** votre data warehouse **vers** une propriété Google Analytics 4, via la **Data Manager API** de Google. Utilisez-le pour faire remonter dans vos rapports et audiences GA4 les événements que la balise Google ne voit pas (commandes confirmées dans votre back-office, ventes en magasin, remboursements, leads qualifiés).

Pour envoyer des conversions hors ligne destinées aux enchères Google Ads, utilisez le connecteur **Google Ads (Reverse)**. Les deux connecteurs peuvent fonctionner côte à côte sur les mêmes tables sources.
{% endhint %}

***

## Prérequis

* Un **compte Google** avec un accès **Editor** à la propriété GA4 cible.
* Une propriété GA4 avec **un seul flux de données web** (ou un unique flux de données d'application). QUANTI: détecte le flux automatiquement, voir [Notes](#notes).
* Un **GA4 Client ID** (ou App Instance ID) pour chaque événement, dans votre data warehouse. En pratique, il vient de l'export BigQuery natif de GA4, où `user_pseudo_id` **est** le Client ID, ou d'une colonne captée sur votre site. La balise QUANTI: ne le collecte pas.
* Une table ou une vue source dans votre data warehouse, avec **une ligne par événement**.

***

## Authentification

Le connecteur utilise **Google OAuth 2.0**. Vous autorisez QUANTI: une seule fois depuis l'écran de configuration ; aucune clé API à copier.

Scopes demandés : `datamanager` (envoyer les événements), `analytics.readonly` (lister vos comptes, propriétés et flux de données) et `userinfo.email`.

***

## Instructions de configuration

{% stepper %}
{% step %}
**Autorisez votre compte Google**

Cliquez sur **Continue with Google** et connectez-vous avec le compte Google qui dispose d'un accès **Editor** à la propriété GA4 vers laquelle vous voulez envoyer les événements.
{% endstep %}

{% step %}
**Sélectionnez votre compte GA4**

Sélectionnez le compte Google Analytics auquel la propriété appartient.
{% endstep %}

{% step %}
**Sélectionnez votre propriété**

Choisissez la propriété GA4 qui recevra les événements. Son flux de données web est détecté automatiquement.
{% endstep %}

{% step %}
**Choisissez vos types d'événements**

Choisissez les événements que vous voulez envoyer : **Purchase**, **Refund** ou **Custom event** pour envoyer un événement de votre choix. Chaque modèle est fourni avec les paramètres qui comptent pour lui.
{% endstep %}

{% step %}
**Nommez votre connecteur**

Donnez un nom au connecteur, puis cliquez sur **Create**. La table source et le mapping des champs de chaque modèle d'événement activé se configurent dans l'onglet **Mapping** après la création.
{% endstep %}
{% endstepper %}

***

## Modèle de données

Chaque modèle d'événement lit sa propre table (ou vue) source. QUANTI: transforme chaque ligne en un événement GA4 et l'envoie à la propriété sélectionnée.

```mermaid
flowchart LR
    subgraph DW["Your data warehouse"]
        P["ga4_purchase source<br/>PK transaction_id"]
        R["ga4_refund source<br/>PK transaction_id"]
        C["ga4_custom source<br/>PK event_id"]
    end
    Q["QUANTI:<br/>hash PII · check 72 h window<br/>check Client ID"]
    G["GA4 property<br/>web data stream"]
    P -- "purchase" --> Q
    R -- "refund" --> Q
    C -- "event name set in Mapping tab" --> Q
    Q -- "Data Manager API<br/>events:ingest" --> G
```

***

## Types d'événements

### Purchase

Envoie des événements `purchase` server-side. Utilisez-le pour faire remonter le revenu hors ligne ou de back-office (commandes confirmées après paiement, ventes en magasin) dans vos rapports et audiences GA4, à côté de ce que la balise Google collecte sur le site.

Une ligne par achat, ou une ligne par article acheté, voir [Articles du panier](#articles-du-panier).

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `transaction_id` | STRING | ✅ | Identifiant de la commande (clé primaire). Exigé par GA4 pour les événements d'achat, et utilisé comme clé de déduplication avec l'événement côté client. |
| `event_timestamp` | TIMESTAMP | ✅ | Horodatage UTC de l'événement (RFC3339). GA4 rejette tout ce qui date de plus de **72 heures** : les lignes hors de cette fenêtre sont ignorées et signalées comme `EVENT_TIMESTAMP_TOO_OLD`. |
| `value` | FLOAT | ✅ | Revenu total de l'achat dans la devise indiquée. |
| `currency` | STRING | ✅ | Code de devise ISO 4217 (`EUR`, `USD`, `GBP`…). |
| `client_id` | STRING | - | GA4 Client ID du visiteur web, c'est-à-dire la valeur que GA4 exporte sous le nom `user_pseudo_id`. Chaque ligne a besoin de `client_id` ou de `app_instance_id`, voir [Identifiant utilisateur](#identifiant-utilisateur). |
| `session_id` | STRING | - | Session GA4 de la visite à laquelle l'événement appartient, soit `ga_session_id` dans l'export BigQuery natif de GA4. Envoyé avec le Client ID comme paramètre d'événement `session_id`, pour que GA4 puisse compter l'événement dans cette session. |
| `app_instance_id` | STRING | - | Identifiant d'instance d'application Firebase, l'équivalent du Client ID pour les applications. Uniquement pour les flux de données d'application. |
| `user_id` | STRING | - | Votre propre identifiant utilisateur, pour la mesure User-ID. Utilisez-le lorsque l'événement provient d'un contexte connecté. |
| `gclid` | STRING | - | Identifiant de clic Google capté au moment de la conversion. Améliore l'attribution. |
| `item_id` | STRING | - | Identifiant du produit acheté (SKU). Un article par ligne. |
| `item_name` | STRING | - | Nom lisible du produit. |
| `quantity` | INTEGER | - | Nombre d'unités pour cet article. |
| `unit_price` | FLOAT | - | Prix d'une unité, dans la devise de l'événement. |
| `email` | STRING | - | E-mail de l'utilisateur. QUANTI: le normalise (minuscules, espaces supprimés, règles Gmail sur les points et les alias) puis le hache en SHA-256. |
| `phone_number` | STRING | - | Téléphone de l'utilisateur. QUANTI: le normalise au format E.164 (région par défaut FR) puis le hache en SHA-256. |
| `first_name` | STRING | - | Prénom de l'utilisateur. Haché en SHA-256. |
| `last_name` | STRING | - | Nom de l'utilisateur. Haché en SHA-256. |
| `country_code` | STRING | - | Code pays ISO 3166-1 alpha-2 (`FR`, `US`…). Envoyé sans hachage, comme Google l'attend. |
| `postal_code` | STRING | - | Code postal. Envoyé sans hachage, comme Google l'attend. |
| `consent_ad_user_data` | STRING | - | Consentement DMA à l'envoi des données de cet utilisateur à Google, voir [Consentement](#consentement-et-dma-utilisateurs-européens). |
| `consent_ad_personalization` | STRING | - | Consentement DMA à l'utilisation des données de cet utilisateur pour la personnalisation des annonces. |

### Refund

Envoie des événements `refund` pour que le revenu rapporté reflète ce qui a réellement été conservé. Mappez le **même Transaction ID que l'achat d'origine** : GA4 s'en sert pour rattacher le remboursement à la commande.

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `transaction_id` | STRING | ✅ | Identifiant de la commande remboursée (clé primaire). Doit correspondre au Transaction ID envoyé avec l'événement d'achat d'origine. |
| `event_timestamp` | TIMESTAMP | ✅ | Horodatage UTC de l'événement (RFC3339). Doit dater de moins de **72 heures**. |
| `value` | FLOAT | - | Montant remboursé dans la devise indiquée. Laissez ce champ non mappé pour un remboursement intégral de la commande d'origine. |
| `currency` | STRING | - | Code de devise ISO 4217. Obligatoire dès qu'une valeur est envoyée. |
| `client_id` | STRING | - | GA4 Client ID (`user_pseudo_id`). Chaque ligne a besoin de `client_id` ou de `app_instance_id`. |
| `session_id` | STRING | - | Session GA4 de la visite (`ga_session_id` dans l'export BigQuery de GA4), envoyée comme paramètre d'événement `session_id`. |
| `app_instance_id` | STRING | - | Identifiant d'instance d'application Firebase. Uniquement pour les flux de données d'application. |
| `user_id` | STRING | - | Votre propre identifiant utilisateur, pour la mesure User-ID. |
| `gclid` | STRING | - | Identifiant de clic Google capté au moment de la conversion. |
| `item_id` | STRING | - | Identifiant du produit remboursé (SKU). Un article par ligne. |
| `item_name` | STRING | - | Nom lisible du produit. |
| `quantity` | INTEGER | - | Nombre d'unités pour cet article. |
| `unit_price` | FLOAT | - | Prix d'une unité, dans la devise de l'événement. |
| `email` | STRING | - | E-mail de l'utilisateur, normalisé puis haché en SHA-256. |
| `phone_number` | STRING | - | Téléphone de l'utilisateur, normalisé au format E.164 puis haché en SHA-256. |
| `first_name` | STRING | - | Prénom de l'utilisateur, haché en SHA-256. |
| `last_name` | STRING | - | Nom de l'utilisateur, haché en SHA-256. |
| `country_code` | STRING | - | Code pays ISO 3166-1 alpha-2. Envoyé sans hachage. |
| `postal_code` | STRING | - | Code postal. Envoyé sans hachage. |
| `consent_ad_user_data` | STRING | - | Consentement DMA : Ad User Data. |
| `consent_ad_personalization` | STRING | - | Consentement DMA : Ad Personalization. |

### Custom event

Envoie n'importe quel événement de votre choix. Contrairement à Purchase et Refund, vous choisissez vous-même le **nom de l'événement** dans l'onglet **Mapping** : soit un événement recommandé par GA4 (`sign_up`, `login`, `add_to_cart`, `begin_checkout`, `search`…), soit un nom qui vous est propre. Les noms d'événements réservés par GA4 sont rejetés (`INVALID_EVENT_NAME`).

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `event_id` | STRING | ✅ | Identifiant unique de l'événement (clé primaire). QUANTI: envoie chaque Event ID **une seule fois**, voir [Chaque événement personnalisé est envoyé une seule fois](#chaque-événement-personnalisé-est-envoyé-une-seule-fois). Également envoyé à GA4 comme paramètre d'événement, ce qui aide au débogage dans DebugView. |
| `event_timestamp` | TIMESTAMP | ✅ | Horodatage UTC de l'événement (RFC3339). Doit dater de moins de **72 heures**. |
| `client_id` | STRING | - | GA4 Client ID (`user_pseudo_id`). Chaque ligne a besoin de `client_id` ou de `app_instance_id`. |
| `session_id` | STRING | - | Session GA4 de la visite (`ga_session_id` dans l'export BigQuery de GA4), envoyée comme paramètre d'événement `session_id`. |
| `app_instance_id` | STRING | - | Identifiant d'instance d'application Firebase. Uniquement pour les flux de données d'application. |
| `user_id` | STRING | - | Votre propre identifiant utilisateur, pour la mesure User-ID. |
| `gclid` | STRING | - | Identifiant de clic Google capté au moment de la conversion. |
| `transaction_id` | STRING | - | Identifiant de transaction, lorsque l'événement se rapporte à une commande. |
| `value` | FLOAT | - | Valeur monétaire de l'événement, lorsqu'il en a une. |
| `currency` | STRING | - | Code de devise ISO 4217. Obligatoire dès qu'une valeur est envoyée. |
| `email` | STRING | - | E-mail de l'utilisateur, normalisé puis haché en SHA-256. |
| `phone_number` | STRING | - | Téléphone de l'utilisateur, normalisé au format E.164 puis haché en SHA-256. |
| `first_name` | STRING | - | Prénom de l'utilisateur, haché en SHA-256. |
| `last_name` | STRING | - | Nom de l'utilisateur, haché en SHA-256. |
| `country_code` | STRING | - | Code pays ISO 3166-1 alpha-2. Envoyé sans hachage. |
| `postal_code` | STRING | - | Code postal. Envoyé sans hachage. |
| `consent_ad_user_data` | STRING | - | Consentement DMA : Ad User Data. |
| `consent_ad_personalization` | STRING | - | Consentement DMA : Ad Personalization. |

### Paramètres personnalisés

En plus des champs du modèle, vous pouvez ajouter **vos propres paramètres** à n'importe quel type d'événement (marge, canal, type de client…) : cliquez sur **Add custom parameter** dans l'onglet Mapping, nommez-le, puis choisissez sa colonne source. Chacun est envoyé à GA4 comme paramètre d'événement de type **texte**, sous le nom que vous lui avez donné.

* Le nom suit les règles de GA4 : il commence par une lettre, ne contient que des lettres, des chiffres et des underscores, 40 caractères au plus. Les noms commençant par `google_`, `ga_` ou `firebase_` sont réservés par GA4.
* Un nom déjà envoyé ailleurs par le modèle (`client_id`, `email`, `value`, `currency`…) est refusé : utilisez plutôt le champ du modèle.
* **Aucune donnée personnelle.** Un paramètre personnalisé est envoyé sans hachage, et GA4 interdit les données personnelles dans les paramètres d'événement. Les noms qui en désignent une (`email`, `phone`, `first_name`, `address`…) sont refusés ; les e-mails, téléphones et noms passent par les champs hachés du modèle.
* Jusqu'à **15** paramètres personnalisés par envoi : GA4 conserve au plus 25 paramètres par événement.

Pour voir un paramètre personnalisé dans vos rapports GA4, enregistrez-le comme **dimension personnalisée** (ou métrique) dans GA4 Admin.

{% hint style="info" %}
**Le hachage est automatique.** QUANTI: normalise et hache `email`, `phone_number`, `first_name` et `last_name` en SHA-256 avant qu'aucune donnée ne quitte votre data warehouse. Mappez des valeurs brutes et lisibles : ne les hachez pas au préalable.
{% endhint %}

***

## Chaque événement personnalisé est envoyé une seule fois

GA4 compte **chaque** événement qu'il reçoit : il ne reconnaît pas un événement déjà reçu, même avec le même `event_id`. L'envoi **Custom event** fonctionne donc en mode **Add only** : QUANTI: garde la trace des Event ID déjà envoyés, et chaque synchronisation n'envoie que ceux qu'elle n'a jamais envoyés.

* La [fenêtre de rattrapage (lookback window)](#planification) relit tout de même les derniers jours, pour récupérer les événements arrivés tardivement dans votre data warehouse, sans rien envoyer deux fois. Lancer **Sync now** sur les mêmes jours ne les renvoie pas non plus.
* Une ligne qui a **changé** après son envoi n'est pas renvoyée : GA4 ne peut pas mettre à jour un événement qu'il a déjà reçu. Exception : une ligne ignorée auparavant (sans Client ID, par exemple) et corrigée depuis est envoyée à la synchronisation suivante.
* Donnez à **chaque événement son propre Event ID**. Si deux événements différents partagent un même Event ID, seul le premier parvient à GA4.
* **Full resync** n'est pas disponible sur les envois GA4 : il renverrait tous les événements de la fenêtre, et GA4 les compterait deux fois.

**Purchase** et **Refund** conservent le mode **Insert** : une commande peut s'étendre sur plusieurs lignes (une par article, ou plusieurs remboursements partiels), et elles partagent toutes son Transaction ID.

{% hint style="warning" %}
Planifiez l'envoi **après** les connecteurs qui alimentent sa table source. Une synchronisation qui trouve la source encore vide laisse une trace vide, et la synchronisation suivante renvoie toute la fenêtre.
{% endhint %}

***

## Identifiant utilisateur

GA4 rattache un événement server-side à un appareil. Chaque ligne a donc besoin d'un **`client_id`** (web) ou d'un **`app_instance_id`** (application).

`user_id`, `gclid` et les données utilisateur hachées **enrichissent** l'événement mais ne remplacent pas le Client ID. Une ligne sans `client_id` ni `app_instance_id` est ignorée et signalée comme `MISSING_USER_IDENTIFIER`.

***

## Articles du panier

`item_id`, `item_name`, `quantity` et `unit_price` décrivent **un article par ligne**. Pour un panier de plusieurs articles, envoyez une ligne par article, ou laissez ces colonnes non mappées pour n'envoyer que le total de la transaction.

***

## Consentement et DMA (utilisateurs européens)

Deux champs facultatifs portent le signal de consentement **ligne par ligne**, sur tous les types d'événements :

| Champ | Valeurs acceptées | Signification |
|---|---|---|
| `consent_ad_user_data` | `granted` / `denied` (ou `true` / `false`, `1` / `0`) | Consentement à l'envoi des données de cet utilisateur à Google |
| `consent_ad_personalization` | idem | Consentement à l'utilisation de ces données pour la personnalisation des annonces |

Mappez la colonne de consentement captée par votre balise ou votre CMP. Si elle n'est pas mappée, aucun signal de consentement n'est envoyé et les données de l'EEE risquent d'être inutilisables.

***

## Planification

| Paramètre | Par défaut | Options |
|---|---|---|
| **Fréquence** | Quotidienne | - |
| **Heure de synchronisation** | 3 h 00 | - |
| **Fenêtre de rattrapage** | 2 jours | 1, 2 jours |

{% hint style="warning" %}
**Pas de rattrapage de l'historique.** GA4 refuse tout événement de plus de **72 heures**, c'est pourquoi la fenêtre de rattrapage s'arrête à 2 jours. Les événements qui n'ont pas pu être envoyés dans cette fenêtre (par exemple après plusieurs exécutions en échec d'affilée) ne peuvent pas être envoyés plus tard.
{% endhint %}

***

## Notes

* Le connecteur envoie les événements au flux de données de la propriété, détecté automatiquement au début de chaque exécution. Les flux web sont prioritaires sur les flux d'application ; un flux d'application unique est également utilisable. Une propriété qui expose **plusieurs flux de données web** est refusée, plutôt que d'envoyer les événements au mauvais flux.
* La Data Manager API accepte ou rejette un lot d'événements **en bloc**. C'est pourquoi QUANTI: écarte les lignes invalides (trop anciennes, sans Client ID) avant l'envoi, au lieu de laisser une ligne faire rejeter les autres.
* Tout champ qui n'est pas un champ GA4 structuré est envoyé comme **paramètre d'événement**, tout comme les [paramètres personnalisés](#paramètres-personnalisés).
* Les événements server-side apparaissent en quelques minutes dans **GA4 → Reports → Realtime**, ainsi que dans **DebugView**.

***

## Dépannage

<details>

<summary>Des lignes sont ignorées avec EVENT_TIMESTAMP_TOO_OLD</summary>

Le `event_timestamp` date de plus de 72 heures au moment de l'exécution. GA4 n'accepte pas ces événements. Assurez-vous que la table source est actualisée avant l'exécution du connecteur, et que `event_timestamp` contient l'heure réelle de l'événement en UTC.

</details>

<details>

<summary>Des lignes sont ignorées avec MISSING_USER_IDENTIFIER</summary>

La ligne n'a ni `client_id` ni `app_instance_id`. Un `user_id` ou un `gclid` seul ne suffit pas. Mappez le GA4 Client ID, soit `user_pseudo_id` dans l'export BigQuery natif de GA4.

</details>

<details>

<summary>L'exécution échoue avec PERMISSION_DENIED</summary>

Le compte Google utilisé pour autoriser QUANTI: n'a pas d'accès **Editor** à la propriété GA4. Accordez-lui l'accès Editor sur la propriété, puis relancez le connecteur. Contactez le support QUANTI: si l'erreur persiste.

</details>

<details>

<summary>Un événement personnalisé est rejeté avec INVALID_EVENT_NAME</summary>

Le nom d'événement saisi dans l'onglet Mapping est réservé par GA4. Choisissez un autre nom.

</details>

<details>

<summary>Un événement apparaît plusieurs fois dans GA4</summary>

GA4 compte chaque événement qu'il reçoit. Sur un envoi **Custom event**, chaque Event ID est envoyé une seule fois : vérifiez que votre source donne à chaque événement son propre `event_id`, et qu'il est stable d'un jour à l'autre (un identifiant reconstruit à chaque actualisation ressemble à un nouvel événement). Sur **Purchase**, GA4 s'appuie sur le `transaction_id` pour reconnaître une commande : mappez-le.

</details>

<details>

<summary>Besoin d'aide ?</summary>

Contactez le support QUANTI: à l'adresse support@quanti.io ou consultez notre documentation sur https://www.quanti.io/learn/fr

</details>

### event_id : Event ID

Identifie chaque événement personnalisé : QUANTI: n'envoie un Event ID donné à GA4 qu'une seule fois, puisque GA4 compte chaque événement qu'il reçoit, même un événement déjà reçu.

**Où le trouver**

Une colonne de votre source, unique par événement et stable d'une actualisation à l'autre : un identifiant de commande, un identifiant de lead, ou une clé construite à partir de ceux-ci (identifiant de commande + type d'événement). Évitez les numéros de ligne ou les identifiants générés à chaque actualisation de la vue.

**Pourquoi c'est important**

S'attendre à ce que GA4 écarte les événements qu'il a déjà reçus : il ne le fait pas, et avant que cet envoi n'envoie chaque Event ID une seule fois, les mêmes événements étaient comptés deux ou trois fois dans les rapports. Aujourd'hui, le risque est inverse : un Event ID partagé par deux événements différents n'envoie que le premier, et un identifiant reconstruit à chaque actualisation paraît nouveau chaque jour et est renvoyé.
