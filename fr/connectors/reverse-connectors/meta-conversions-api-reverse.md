---
description: 'Suivez notre guide de configuration pour envoyer des événements côté serveur de QUANTI: vers Meta avec la Conversions API'
---

# Meta Conversions API (Reverse)

{% hint style="info" %}
**Connecteur reverse** : ce connecteur envoie des événements côté serveur **depuis** votre data warehouse **vers** vos Pixels Meta, via la **Conversions API** (CAPI). Il referme la boucle d'attribution lorsque les événements du Pixel côté client sont bloqués (iOS ATT, bloqueurs de publicité…) et améliore le signal d'audience sur lequel Meta optimise.

Pour envoyer des Custom Audiences, utilisez plutôt le connecteur **Meta Custom Audiences**.
{% endhint %}

***

## Prérequis

* Un compte **Meta Business** ayant accès au compte publicitaire propriétaire de votre ou de vos Pixels.
* Au moins un **Pixel Meta** rattaché à ce compte publicitaire.
* Une table ou une vue source dans votre data warehouse, avec **une ligne par événement**.
* Pour dédupliquer avec votre Pixel navigateur : le **même `event_id`** stocké des deux côtés.

***

## Authentification

L'authentification utilise **Facebook OAuth 2.0**. Pendant la configuration, l'autorisation de QUANTI: se fait sur Meta, vers lequel vous êtes redirigé.

Autorisations demandées : `ads_management`, `ads_read`, `business_management`.

***

## Instructions de configuration

{% stepper %}
{% step %}
**Autorisez votre compte Meta**

Cliquez sur **Continue with Facebook** et connectez votre compte Meta Business pour permettre à QUANTI: d'envoyer des événements côté serveur à vos Pixels.
{% endstep %}

{% step %}
**Sélectionnez votre compte publicitaire**

Sélectionnez le compte publicitaire Meta propriétaire des Pixels vers lesquels vous souhaitez envoyer des événements.
{% endstep %}

{% step %}
**Sélectionnez vos Pixels**

Choisissez un ou plusieurs Pixels du compte publicitaire sélectionné. Chaque Pixel devient une cible pour les événements Conversions API : chaque événement est envoyé à **chacun** des Pixels sélectionnés.
{% endstep %}

{% step %}
**Choisissez vos types d'événements**

Choisissez les événements que vous souhaitez envoyer. Chaque événement standard Meta (Purchase, Lead, AddToCart, Subscribe…) a son propre modèle, avec les paramètres qui comptent pour lui. Choisissez **Custom event** pour envoyer une conversion qui vous est propre.
{% endstep %}

{% step %}
**Nommez votre connecteur**

Donnez un nom au connecteur, puis cliquez sur **Create**. La source, le mapping des champs (et le nom de l'événement pour Custom event) se configurent dans l'onglet **Mapping** après la création.
{% endstep %}
{% endstepper %}

***

## Modèle de données

Chaque modèle d'événement lit sa propre table (ou vue) source. QUANTI: transforme chaque ligne en un événement Conversions API et l'envoie à chaque Pixel sélectionné.

```mermaid
flowchart LR
    subgraph DW["Your data warehouse"]
        S1["capi_purchase source<br/>PK event_id"]
        S2["capi_lead source<br/>PK event_id"]
        S3["… one source per<br/>standard event template"]
        S4["capi_custom source<br/>PK event_id<br/>optional event_name column"]
    end
    Q["QUANTI:<br/>normalize + hash PII"]
    P1["Meta Pixel A"]
    P2["Meta Pixel B"]
    S1 -- "Purchase" --> Q
    S2 -- "Lead" --> Q
    S3 --> Q
    S4 -- "name from Mapping tab<br/>or event_name column" --> Q
    Q -- "Conversions API<br/>POST /pixel_id/events" --> P1
    Q -- "Conversions API<br/>POST /pixel_id/events" --> P2
```

***

## Champs communs

Tous les modèles d'événements (événements standard et Custom event) partagent les champs ci-dessous. Chaque type d'événement y ajoute ensuite ses propres [paramètres d'événement](#types-dévénements).

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `event_id` | STRING | ✅ | Identifiant unique de l'événement (clé primaire). Sert de clé de déduplication avec l'événement du Pixel côté client : envoyez la même valeur des deux côtés. |
| `event_time` | TIMESTAMP | ✅ | Horodatage UTC de l'événement, envoyé à Meta sous forme d'epoch Unix. Doit se situer dans les **7 jours** précédant l'envoi. |
| `action_source` | STRING | ✅ | Origine de l'événement : `website`, `app`, `physical_store`, `phone_call`, `chat`, `email`, `system_generated` ou `other`. Vaut `website` par défaut lorsque la colonne est vide. |
| `event_source_url` | STRING | - | URL de la page où l'événement s'est produit. Améliore la qualité de correspondance lorsque `action_source` vaut `website`. |
| `email` | STRING | - | E-mail de l'utilisateur. QUANTI: le normalise (minuscules, tous les espaces supprimés) puis le hache en SHA-256. |
| `phone` | STRING | - | Téléphone de l'utilisateur. QUANTI: le normalise au format E.164 (région par défaut : FR) puis le hache en SHA-256. |
| `first_name` | STRING | - | Prénom de l'utilisateur. Mis en minuscules (accents conservés, comme Meta l'attend) et haché en SHA-256. |
| `last_name` | STRING | - | Nom de l'utilisateur. Mis en minuscules (accents conservés, comme Meta l'attend) et haché en SHA-256. |
| `city` | STRING | - | Ville de l'utilisateur. Meta l'attend sans espaces ni ponctuation (par exemple `newyork`) : QUANTI: la met en minuscules et la hache, mais ne supprime pas les espaces. |
| `state` | STRING | - | Code d'État ou de région à deux lettres (par exemple `ca`). Mis en minuscules et haché. |
| `postal_code` | STRING | - | Code postal (les 5 premiers chiffres uniquement pour les États-Unis). Haché, casse conservée. |
| `country_code` | STRING | - | Code pays ISO 3166-1 à deux lettres (par exemple `fr`). Mis en minuscules et haché. |
| `date_of_birth` | STRING | - | Date de naissance au format `YYYYMMDD`. Hachée. |
| `gender` | STRING | - | Une seule lettre : `f` ou `m`. Hachée. |
| `external_id` | STRING | - | Votre propre identifiant utilisateur stable (identifiant CRM, numéro client…). Haché. L'un des signaux de correspondance les plus forts lorsque le même identifiant est aussi envoyé par le Pixel navigateur. |
| `client_ip_address` | STRING | - | Adresse IP du navigateur qui a déclenché l'événement. Envoyée sans hachage, comme l'exige Meta. |
| `client_user_agent` | STRING | - | User agent du navigateur qui a déclenché l'événement. Envoyé sans hachage, comme l'exige Meta. |
| `fbc` | STRING | - | Identifiant de clic Facebook capturé à l'arrivée sur le site (cookie `_fbc`). |
| `fbp` | STRING | - | Identifiant de navigateur Facebook (cookie `_fbp`). |

{% hint style="info" %}
**Le hachage est automatique.** QUANTI: normalise et hache les données utilisateur en SHA-256 avant de les envoyer à Meta. Mappez des valeurs brutes et lisibles : ne les hachez pas au préalable.
{% endhint %}

***

## Types d'événements

Les modèles sont regroupés en deux sections : **Standard events** (un modèle par événement standard Meta, le nom de l'événement est intégré) et **Custom event**.

Les paramètres d'événement ci-dessous viennent **en plus** des [champs communs](#champs-communs). Définitions partagées :

| Paramètre | Type | Description |
|---|---|---|
| `value` | FLOAT | Valeur monétaire de l'événement, dans la devise ci-dessous. Meta l'utilise pour l'optimisation sur la valeur et le reporting du ROAS. |
| `currency` | STRING | Code devise ISO 4217 (`EUR`, `USD`, `GBP`…). Obligatoire dès que `value` est renseigné. |
| `content_ids` | STRING | Liste, séparée par des virgules, des identifiants de produits / SKU concernés par l'événement. |
| `content_type` | STRING | `product` ou `product_group` : indique à Meta comment interpréter les identifiants de contenu par rapport à votre catalogue. |
| `content_name` | STRING | Nom de la page ou du produit associé à l'événement. |
| `content_category` | STRING | Catégorie de la page ou du produit associé à l'événement. |
| `num_items` | INTEGER | Nombre d'articles concernés par l'événement (taille du panier, quantité commandée…). |
| `order_id` | STRING | Votre référence de commande. Permet à Meta de dédupliquer les envois répétés d'une même transaction. |
| `predicted_ltv` | FLOAT | Valeur vie client prédite de l'utilisateur : alimente l'optimisation sur la valeur de Meta. |
| `search_string` | STRING | Terme de recherche saisi par l'utilisateur. |
| `status` | STRING | Statut de l'inscription ou de l'abonnement (par exemple `completed`, `trial`). |

### Purchase

Événement `Purchase` : un achat est finalisé. C'est l'événement sur lequel Meta optimise les campagnes.

| Paramètre | Obligatoire |
|---|---|
| `value` | ✅ |
| `currency` | ✅ |
| `content_ids` | - |
| `content_type` | - |
| `content_name` | - |
| `content_category` | - |
| `num_items` | - |
| `order_id` | - |

### Lead

Événement `Lead` : un lead est capturé (envoi de formulaire, lead B2B, conversion hors site web…).

| Paramètre | Obligatoire |
|---|---|
| `value` | - |
| `currency` | - |
| `content_name` | - |
| `content_category` | - |
| `predicted_ltv` | - |

### AddPaymentInfo

Événement `AddPaymentInfo` : des informations de paiement sont saisies pendant le passage en caisse.

| Paramètre | Obligatoire |
|---|---|
| `value` | - |
| `currency` | - |
| `content_ids` | - |
| `content_type` | - |
| `content_category` | - |
| `num_items` | - |

### AddToCart

Événement `AddToCart` : un produit est ajouté au panier.

| Paramètre | Obligatoire |
|---|---|
| `value` | - |
| `currency` | - |
| `content_ids` | - |
| `content_type` | - |
| `content_name` | - |
| `content_category` | - |
| `num_items` | - |

### AddToWishlist

Événement `AddToWishlist` : un produit est ajouté à une liste de souhaits.

| Paramètre | Obligatoire |
|---|---|
| `value` | - |
| `currency` | - |
| `content_ids` | - |
| `content_type` | - |
| `content_name` | - |
| `content_category` | - |

### CompleteRegistration

Événement `CompleteRegistration` : un formulaire d'inscription est rempli (création de compte, newsletter…).

| Paramètre | Obligatoire |
|---|---|
| `value` | - |
| `currency` | - |
| `status` | - |
| `content_name` | - |

### Contact

Événement `Contact` : un contact est établi avec votre entreprise (téléphone, SMS, e-mail, chat…). Champs communs uniquement.

### CustomizeProduct

Événement `CustomizeProduct` : un produit est personnalisé à l'aide d'un outil de configuration.

| Paramètre | Obligatoire |
|---|---|
| `content_ids` | - |
| `content_type` | - |
| `content_name` | - |

### Donate

Événement `Donate` : un don est effectué.

| Paramètre | Obligatoire |
|---|---|
| `value` | - |
| `currency` | - |

### FindLocation

Événement `FindLocation` : un utilisateur recherche l'un de vos points de vente physiques.

| Paramètre | Obligatoire |
|---|---|
| `content_ids` | - |
| `content_type` | - |
| `content_name` | - |

### InitiateCheckout

Événement `InitiateCheckout` : le passage en caisse est lancé.

| Paramètre | Obligatoire |
|---|---|
| `value` | - |
| `currency` | - |
| `content_ids` | - |
| `content_type` | - |
| `content_category` | - |
| `num_items` | - |

### PageView

Événement `PageView` : une page est vue. Champs communs uniquement.

### Schedule

Événement `Schedule` : un rendez-vous est pris. Champs communs uniquement.

### Search

Événement `Search` : une recherche est effectuée sur votre site.

| Paramètre | Obligatoire |
|---|---|
| `search_string` | - |
| `value` | - |
| `currency` | - |
| `content_ids` | - |
| `content_type` | - |
| `content_category` | - |

### StartTrial

Événement `StartTrial` : un essai gratuit est lancé.

| Paramètre | Obligatoire |
|---|---|
| `value` | - |
| `currency` | - |
| `predicted_ltv` | - |

### SubmitApplication

Événement `SubmitApplication` : une candidature ou une demande est déposée (emploi, programme, crédit…).

| Paramètre | Obligatoire |
|---|---|
| `value` | - |
| `currency` | - |
| `content_name` | - |
| `content_category` | - |

### Subscribe

Événement `Subscribe` : un abonnement payant est lancé.

| Paramètre | Obligatoire |
|---|---|
| `value` | - |
| `currency` | - |
| `predicted_ltv` | - |
| `order_id` | - |

### ViewContent

Événement `ViewContent` : une page clé est vue (fiche produit, landing page…).

| Paramètre | Obligatoire |
|---|---|
| `value` | - |
| `currency` | - |
| `content_ids` | - |
| `content_type` | - |
| `content_name` | - |
| `content_category` | - |

### Custom event

Envoie n'importe quel événement côté serveur. Vous choisissez vous-même le nom de l'événement : soit un événement standard Meta, soit un événement personnalisé qui vous est propre, que vous pouvez ensuite transformer en conversion personnalisée dans Meta Events Manager.

Deux façons de nommer l'événement, exclusives l'une de l'autre :

* **Un seul événement pour toute la table** : saisissez le nom de l'événement dans l'onglet **Mapping**. Il s'applique à toutes les lignes.
* **Plusieurs événements depuis une seule table** : mappez le champ `event_name` sur une colonne de votre source. Chaque ligne est envoyée sous son propre nom d'événement. Une ligne dont `event_name` est vide est **ignorée**, jamais envoyée sous un autre événement.

Custom event accepte tous les [champs communs](#champs-communs), plus :

| Paramètre | Type | Obligatoire | Description |
|---|---|---|---|
| `event_name` | STRING | - | Nom de l'événement Meta porté par la ligne. Ne le mappez que pour envoyer plusieurs événements différents depuis la même table. |
| `value` | FLOAT | - | Valeur monétaire de l'événement. Exigée par Meta pour les événements optimisés sur la valeur (Purchase, Subscribe, StartTrial…). |
| `currency` | STRING | - | Code devise ISO 4217. Obligatoire dès que `value` est renseigné. |
| `content_ids` | STRING | - | Liste, séparée par des virgules, des identifiants de produits / SKU. |
| `content_type` | STRING | - | `product` ou `product_group`. |
| `content_name` | STRING | - | Nom de la page ou du produit. |
| `content_category` | STRING | - | Catégorie de la page ou du produit. |
| `num_items` | INTEGER | - | Nombre d'articles concernés par l'événement. |
| `order_id` | STRING | - | Votre référence de commande. |
| `search_string` | STRING | - | Terme de recherche : pertinent pour l'événement Search. |
| `status` | STRING | - | Statut d'une inscription ou d'un abonnement : pertinent pour CompleteRegistration et Subscribe. |
| `predicted_ltv` | FLOAT | - | Valeur vie client prédite : pertinente pour Lead, Subscribe et StartTrial. |

{% hint style="warning" %}
**Les noms d'événements sont sensibles à la casse chez Meta.** `purchase` n'est pas rejeté : Meta le traite comme un événement personnalisé, et il n'alimente plus l'optimisation. QUANTI: rétablit la casse officielle des noms d'événements standard Meta (`purchase` → `Purchase`), aussi bien dans l'onglet Mapping que sur les valeurs provenant d'une colonne `event_name`. Les noms qui ne sont pas des événements standard sont envoyés tels quels.
{% endhint %}

***

## Tester avec un code d'événement de test

Les événements acceptés par Meta n'apparaissent pas immédiatement dans la vue Pixel d'Events Manager. Pour vérifier une configuration en direct, copiez le **code d'événement de test** depuis **Events Manager → Test events** et collez-le dans l'onglet **Mapping** du push : les événements apparaissent alors dans l'onglet Test events.

{% hint style="danger" %}
**Effacez le code d'événement de test une fois votre test terminé.** Meta exclut les événements de test de l'attribution **et** de l'optimisation. Avec un code laissé en place, les exécutions restent vertes et les événements sont toujours comptés, mais ils ne produisent plus aucun résultat. QUANTI: affiche un badge **Test mode** sur la carte du push tant qu'un code est défini.
{% endhint %}

***

## Planification

| Paramètre | Valeur par défaut | Options |
|---|---|---|
| **Fréquence** | Quotidienne | - |
| **Heure de synchronisation** | 3 h 00 | - |
| **Fenêtre de rattrapage** | 2 jours | 1, 2 jours |
| **Chargement de l'historique** | - | Dates personnalisées, jusqu'à 7 jours |

{% hint style="info" %}
Meta n'accepte que les événements dont l'`event_time` se situe dans les **7 jours** précédant l'envoi. Les lignes plus anciennes ne peuvent pas être envoyées, quelle que soit la plage du chargement de l'historique.
{% endhint %}

***

## Notes

* Chaque événement est envoyé à **chacun** des Pixels sélectionnés.
* Meta répond avec un nombre d'événements reçus, sans détail par événement : un événement invalide est compté comme invalide, mais n'est pas identifié.
* Le Pixel navigateur et la Conversions API dédupliquent sur `event_id` : stockez la même valeur des deux côtés pour éviter de compter un événement deux fois.

***

## Dépannage

<details>

<summary>Les événements sont envoyés mais rien n'apparaît dans Events Manager</summary>

La vue Pixel d'Events Manager est agrégée et différée. Pour voir les événements en direct, utilisez un code d'événement de test (voir [Tester avec un code d'événement de test](#tester-avec-un-code-dévénement-de-test)), et retirez-le une fois le test terminé.

</details>

<details>

<summary>Les exécutions sont vertes mais les campagnes n'obtiennent aucune conversion</summary>

Vérifiez qu'aucun **code d'événement de test** n'est resté dans l'onglet Mapping du push (cherchez le badge **Test mode** sur la carte du push). Les événements de test sont exclus de l'attribution et de l'optimisation.

</details>

<details>

<summary>Un push Custom event ignore certaines lignes</summary>

Lorsqu'une colonne `event_name` est mappée, les lignes où cette colonne est vide sont ignorées plutôt qu'envoyées sous le mauvais événement. Renseignez la colonne, ou passez à un nom d'événement unique saisi dans l'onglet Mapping.

</details>

<details>

<summary>Faible qualité de correspondance dans Events Manager</summary>

Meta fait correspondre les événements à partir des données utilisateur. Mappez autant d'identifiants que vous en avez (`email`, `phone`, `external_id`, `fbc`, `fbp`, `client_ip_address`, `client_user_agent`), sous leur forme brute et lisible. Une colonne déjà hachée dans votre data warehouse serait hachée une seconde fois et ne correspondrait jamais.

</details>

<details>

<summary>Besoin d'aide ?</summary>

Contactez le support QUANTI: à l'adresse support@quanti.io ou consultez notre documentation sur https://www.quanti.io/learn/fr

</details>
