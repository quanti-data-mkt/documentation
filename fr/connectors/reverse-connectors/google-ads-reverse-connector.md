---
description: 'Envoyez des conversions hors ligne et des audiences vers Google Ads avec QUANTI: en suivant notre guide de configuration'
---

# Google Ads (Reverse)

{% hint style="info" %}
Ce connecteur utilise **deux API Google** : la **Data Manager API** (OCI, Enhanced Conversions for Leads, Customer Match) et la **Google Ads API v24** (Conversion Adjustments et configuration du compte). Les deux sont couvertes par une seule autorisation OAuth.
{% endhint %}

***

## Vue d'ensemble

Le connecteur Google Ads Reverse envoie des données **depuis votre data warehouse vers Google Ads**. Il prend en charge cinq types de push :

* **OCI - Standard (revenue)** : importez des conversions hors ligne issues de clics, avec le chiffre d'affaires brut, pour alimenter le Smart Bidding en tROAS
* **OCI - Margin-based Smart Bidding** : identique au précédent, mais avec la marge à la place du chiffre d'affaires, pour optimiser sur la rentabilité
* **Enhanced Conversions for Leads (ECL)** : bouclez l'attribution B2B / génération de leads en envoyant des conversions de leads enrichies de données personnelles (PII) hachées
* **Conversion Adjustments** : modifiez rétroactivement une conversion déjà importée (réévaluation de la valeur, retrait complet ou enrichissement en données personnelles)
* **Customer Match** : synchronisez une audience d'utilisateurs (liste CRM) vers Google Ads pour le ciblage, l'exclusion ou comme base pour Performance Max

Plusieurs types de push peuvent être activés sur un même connecteur. Chacun se configure indépendamment dans l'onglet **Mapping** après la création.

***

## Prérequis

* Un **compte Google** disposant d'un accès administrateur au ou aux comptes Google Ads cibles
* Un **MCC Google Ads** (Manager Account), requis pour l'accès à l'API, même pour un seul compte. L'accès à l'API doit être activé sur le MCC.
* Pour OCI et ECL : une **action de conversion** configurée dans Google Ads avec le bon type (`import from clicks` pour OCI, `enhanced conversions for leads` pour ECL)
* Pour ECL en particulier : les conditions d'utilisation **Enhanced Conversions for Leads** doivent être acceptées dans l'interface de Google Ads (Admin → Conversions → Settings)
* Pour Conversion Adjustments : le compte cible doit être inscrit sur la liste d'autorisation (allowlist) du Conversion Upload Service (comptes bénéficiant d'un droit acquis uniquement, les nouveaux comptes utilisent Data Manager)

***

## Instructions de configuration

{% stepper %}
{% step %}
**Autorisez votre compte Google**

Cliquez sur **Continue with Google** et connectez-vous avec le compte Google qui a accès à votre MCC et à vos comptes clients.

QUANTI: demande les scopes suivants : `adwords` (accès à la Google Ads API) et `datamanager` (accès à la Data Manager API pour OCI, ECL et Customer Match). Les deux scopes sont requis : si vous avez déjà connecté votre compte Google sans le scope `datamanager`, vous devez renouveler l'autorisation.
{% endstep %}

{% step %}
**Sélectionnez votre MCC (compte de connexion)**

Sélectionnez le **MCC (Manager Account)** à utiliser pour les appels d'API. C'est le compte sous lequel QUANTI: s'authentifie lorsqu'il appelle la Google Ads API. Il doit disposer d'un accès administrateur aux comptes clients sélectionnés à l'étape suivante.

Le Customer ID du MCC est un numéro à 10 chiffres visible dans l'interface de Google Ads (angle supérieur droit). N'incluez pas les tirets.
{% endstep %}

{% step %}
**Sélectionnez vos comptes clients**

Sélectionnez le **compte client Google Ads** (le compte de dernier niveau, dans lequel les conversions et les audiences arriveront). C'est le compte qui contient vos actions de conversion et vos listes d'utilisateurs.

{% hint style="warning" %}
Sélectionnez **un seul compte par connecteur**. Si plusieurs comptes sont sélectionnés, seul le premier reçoit des données : toutes les conversions et toutes les audiences y sont envoyées, et le Customer ID écrit dans le nom de ressource d'une `conversion_action` est ignoré. Pour envoyer des données à plusieurs marques ou clients, créez un connecteur par compte client.
{% endhint %}
{% endstep %}

{% step %}
**Choisissez vos types de push**

Sélectionnez les modèles de push à activer. Chaque modèle correspond à un type de push distinct :

* **OCI - Standard (revenue)** : conversions hors ligne issues de clics, avec la valeur du chiffre d'affaires
* **OCI - Margin-based Smart Bidding** : conversions hors ligne issues de clics, avec la valeur de la marge
* **Enhanced Conversions for Leads** : conversions de leads avec données personnelles hachées
* **Conversion Adjustments** : corrections de conversions déjà importées
* **Customer Match** : synchronisation d'audience depuis votre CRM

Vous pouvez activer plusieurs modèles. La table source et le mapping des champs de chacun se configurent dans l'onglet **Mapping** après la création.
{% endstep %}

{% step %}
**Nommez votre connecteur**

Donnez au connecteur un nom unique au sein de votre projet QUANTI:, puis cliquez sur **Create**. Les requêtes source et les mappings de champs se configurent dans l'onglet **Mapping**.
{% endstep %}
{% endstepper %}

***

## Types de push

### OCI - Standard (revenue)

Importe des conversions hors ligne attribuées à un clic Google Ads. Utilisez ce modèle lorsque votre stratégie de Smart Bidding optimise sur le **chiffre d'affaires brut** (tROAS sur le chiffre d'affaires).

La conversion doit avoir été précédée d'un clic Google Ads : le GCLID est la clé de jointure entre le clic et l'événement hors ligne.

**Champs :**

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `gclid` | STRING | ✅ | Google Click Identifier capturé au moment du clic (généralement stocké dans votre CRM ou sur votre page de destination). Il doit s'agir du GCLID du clic d'origine qui a mené à la conversion, et non d'un clic ultérieur. |
| `conversion_action` | STRING | ✅ | Identifiant de l'action de conversion Google Ads, ou son nom de ressource complet `customers/{customer_id}/conversionActions/{conversion_action_id}`. Pour le trouver : Google Ads → Goals → Conversions → cliquez sur l'action → l'identifiant figure dans l'URL. Ce n'est pas le nom affiché de l'action. L'action doit appartenir au compte client du connecteur. |
| `conversion_time` | TIMESTAMP | ✅ | Horodatage UTC de l'événement de conversion hors ligne (commande confirmée, paiement reçu…). Format : RFC3339 (`2024-11-15T14:32:00Z`). Il doit se situer dans la fenêtre d'attribution de l'action de conversion (jusqu'à 90 jours). |
| `conversion_value` | FLOAT | ✅ | Chiffre d'affaires brut de la conversion, dans la devise indiquée. Utilisé directement par le Smart Bidding pour optimiser le tROAS. |
| `currency` | STRING | ✅ | Code devise ISO 4217 (`EUR`, `USD`, `GBP`…). Il doit correspondre à la devise acceptée par l'action de conversion. |
| `order_id` | STRING | ✅ | Identifiant unique de commande ou de transaction. Utilisé comme clé d'idempotence : si le même `order_id` est importé deux fois, Google déduplique. Sert aussi à référencer la conversion dans les Conversion Adjustments. |
| `consent_ad_user_data` | STRING | - | Signal de consentement DMA pour l'envoi des données de cet utilisateur à Google. Mappez la colonne de consentement issue de votre tag ou de votre CMP. Valeurs acceptées : `granted`, `denied` (ainsi que `true`/`false`, `1`/`0`). Si le champ n'est pas mappé, aucun signal de consentement n'est envoyé : les conversions de l'EEE peuvent être rejetées ou inutilisées. |
| `consent_ad_personalization` | STRING | - | Signal de consentement DMA pour l'utilisation des données de cet utilisateur à des fins de personnalisation des annonces. Mêmes valeurs acceptées que pour `consent_ad_user_data`. Requis pour le remarketing et Customer Match dans l'EEE. |

***

### OCI - Margin-based Smart Bidding

Structure identique à OCI Standard, mais le champ `conversion_value` porte la **marge** plutôt que le chiffre d'affaires brut. Utilisez ce modèle pour apprendre au Smart Bidding à optimiser sur la rentabilité plutôt que sur le chiffre d'affaires.

**Champs :** identiques à OCI Standard. La seule différence de sens concerne `conversion_value` :

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `gclid` | STRING | ✅ | Google Click Identifier capturé au moment du clic. |
| `conversion_action` | STRING | ✅ | Nom de ressource de l'action de conversion (`customers/{customer_id}/conversionActions/{id}`). Il doit s'agir d'une action de conversion dédiée à la marge : ne la mélangez pas avec l'action de chiffre d'affaires. |
| `conversion_time` | TIMESTAMP | ✅ | Horodatage UTC de l'événement de conversion (RFC3339). |
| `conversion_value` | FLOAT | ✅ | **Marge** de la commande (chiffre d'affaires moins coût des marchandises). C'est la valeur sur laquelle le Smart Bidding optimisera : vérifiez qu'elle reflète la marge réelle, et non le chiffre d'affaires. |
| `currency` | STRING | ✅ | Code devise ISO 4217. |
| `order_id` | STRING | ✅ | Identifiant unique de commande. Utilisé comme clé d'idempotence et comme référence pour les futurs Adjustments. |
| `consent_ad_user_data` | STRING | - | Consentement DMA, mêmes valeurs que pour OCI Standard. |
| `consent_ad_personalization` | STRING | - | Consentement DMA, mêmes valeurs que pour OCI Standard. |

{% hint style="info" %}
Google recommande d'utiliser une **action de conversion dédiée** pour les enchères basées sur la marge, distincte de votre action de chiffre d'affaires. Cela évite de polluer vos rapports de chiffre d'affaires avec des montants de marge.
{% endhint %}

***

### Enhanced Conversions for Leads (ECL)

Envoie à Google Ads des événements de conversion de leads enrichis de **données personnelles hachées** (e-mail, téléphone, nom, adresse). ECL boucle l'attribution B2B : lorsqu'un lead clique sur une annonce Google, envoie un formulaire, puis convertit plus tard dans votre CRM, ECL rattache l'événement CRM au clic d'origine grâce à l'identité du lead, même sans GCLID.

QUANTI: normalise et hache automatiquement en SHA-256 tous les champs de données personnelles avant l'envoi :
- **E-mail** : passage en minuscules, suppression de tous les espaces et, pour les adresses `gmail.com`/`googlemail.com`, suppression des points de la partie locale et de tout `+suffix` (spécification de normalisation de Google)
- **Téléphone** : normalisé au format E.164, puis haché
- **Prénom/nom** : passage en minuscules et suppression des espaces en début et en fin, **les accents sont conservés** (la spécification de Google n'impose pas de les retirer, et les retirer réduirait le taux de correspondance sur les noms français ou accentués)
- **Code pays et code postal** : envoyés tels quels, non hachés

**Champs :**

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `order_id` | STRING | ✅ | Identifiant interne du lead (identifiant d'envoi de formulaire, identifiant de lead du CRM…). Utilisé comme clé d'idempotence et comme référence pour les futurs Conversion Adjustments. |
| `conversion_action` | STRING | ✅ | Nom de ressource de l'action de conversion **Enhanced Conversions for Leads** (`customers/{customer_id}/conversionActions/{id}`). L'action doit être de type ECL : une action d'import standard n'accepte pas les données personnelles. |
| `conversion_time` | TIMESTAMP | ✅ | Horodatage UTC de l'événement de lead (envoi de formulaire, qualification MQL, opportunité gagnée…). Format RFC3339. |
| `gclid` | STRING | - | Google Click Identifier capturé à l'envoi du formulaire. Facultatif : Google peut faire correspondre l'événement avec les seules données personnelles, mais fournir le GCLID lorsqu'il est disponible améliore nettement le taux de correspondance. |
| `conversion_value` | FLOAT | - | Valeur du lead : généralement une LTV prédite, un montant d'affaire ou une valeur d'opportunité pondérée par l'étape. |
| `currency` | STRING | - | Code devise ISO 4217. Requis si `conversion_value` est fourni. |
| `email` | STRING | - | Adresse e-mail du lead sous sa forme brute : QUANTI: se charge de la normalisation et du hachage SHA-256 avant l'envoi. Fournissez au moins l'e-mail ou le téléphone pour la correspondance. |
| `phone_number` | STRING | - | Numéro de téléphone du lead (tout format accepté : QUANTI: normalise au format E.164 avec la France comme région par défaut). Haché avant l'envoi. |
| `first_name` | STRING | - | Prénom du lead (brut : QUANTI: le passe en minuscules et le hache). |
| `last_name` | STRING | - | Nom du lead (brut : QUANTI: le passe en minuscules et le hache). |
| `country_code` | STRING | - | Code pays ISO 3166-1 alpha-2 (`FR`, `US`…). Envoyé en clair, utilisé pour la correspondance par adresse. |
| `postal_code` | STRING | - | Code postal. Envoyé en clair, utilisé pour la correspondance par adresse. |
| `consent_ad_user_data` | STRING | - | Signal de consentement DMA. Valeurs acceptées : `granted`, `denied` (ainsi que `true`/`false`, `1`/`0`). Requis pour les leads de l'EEE. |
| `consent_ad_personalization` | STRING | - | Signal de consentement DMA pour la personnalisation. Mêmes valeurs. |

{% hint style="warning" %}
Avant d'activer ECL, vous devez accepter les conditions d'utilisation **Enhanced Conversions for Leads** dans l'interface de Google Ads : **Goals → Conversions → Settings → Enhanced conversions for leads → Turn on**. Sans cela, les imports échouent avec `DESTINATION_ACCOUNT_ENHANCED_CONVERSIONS_TERMS_NOT_SIGNED`.
{% endhint %}

***

### Conversion Adjustments

Corrige rétroactivement une conversion déjà importée via OCI ou ECL. Fenêtre de rattrapage (lookback window) : **90 jours**.

Trois types d'ajustement sont pris en charge :

| Type | Quand l'utiliser |
|---|---|
| `RESTATEMENT` | Mettre à jour la valeur de la conversion (marge révisée, remboursement partiel, commande modifiée). Nécessite `adjusted_value`. |
| `RETRACTION` | Supprimer entièrement la conversion (remboursement total, commande annulée). Aucune valeur nécessaire. |
| `ENHANCEMENT` | Ajouter des données personnelles à une conversion issue d'un clic déjà importée (flux ECL, non applicable à la plupart des cas d'usage). |

{% hint style="info" %}
L'ancienne valeur `RESTATE_VALUE` est acceptée comme alias de `RESTATEMENT`, pour ne pas casser les tables source existantes.
{% endhint %}

**Champs :**

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `order_id` | STRING | ✅ | Identifiant de commande : il doit correspondre exactement à l'`order_id` envoyé dans l'import OCI d'origine. Google s'en sert pour retrouver la conversion à ajuster. |
| `conversion_action` | STRING | ✅ | Nom de ressource de l'action de conversion (`customers/{customer_id}/conversionActions/{id}`). Il doit correspondre à celui utilisé dans l'import d'origine. |
| `adjustment_type` | STRING | ✅ | `RESTATEMENT`, `RETRACTION` ou `ENHANCEMENT`. `RESTATE_VALUE` est accepté comme alias de `RESTATEMENT`. |
| `adjustment_date_time` | TIMESTAMP | ✅ | Horodatage UTC de l'événement d'ajustement (date de remboursement, date d'annulation…). Il doit être **postérieur** à l'heure de la conversion d'origine et se situer dans les 90 jours. Format : RFC3339 (`2024-11-20T10:00:00Z`). |
| `adjusted_value` | FLOAT | - | Nouvelle valeur de la conversion après ajustement. **Requis pour `RESTATEMENT`** : sans lui, la ligne est rejetée. Non utilisé pour `RETRACTION`. |
| `currency` | STRING | - | Code devise ISO 4217. Requis pour `RESTATEMENT` si la conversion d'origine avait une devise. |

{% hint style="warning" %}
Les Conversion Adjustments utilisent la **Google Ads API** (et non la Data Manager API). Ils ne sont disponibles que pour les comptes inscrits sur la liste d'autorisation de `ConversionUploadService` avant le 15 juin 2026. Les nouveaux comptes ne peuvent pas utiliser les Adjustments : contactez le support de QUANTI: si vous en avez besoin pour un nouveau compte.
{% endhint %}

***

### Customer Match

Synchronise une audience d'utilisateurs de votre data warehouse vers une **liste d'utilisateurs** Google Ads. Utilisez-le pour :
- Des listes de retargeting ou d'exclusion (clients du CRM, utilisateurs perdus, acheteurs existants)
- Des bases pour les audiences similaires / Performance Max
- Des audiences d'observation pour les analyses du Smart Bidding

QUANTI: crée automatiquement **une liste d'utilisateurs par push** dans Google Ads, nommée exactement d'après le **Destination name** du push, et la maintient synchronisée. Une fois créée, la liste est suivie par son identifiant : vous pouvez la renommer dans Google Ads sans casser la synchronisation. Les données personnelles sont hachées en SHA-256 avant l'envoi : fournissez au moins un identifiant (e-mail ou téléphone) par ligne pour obtenir un taux de correspondance exploitable.

{% hint style="warning" %}
Choisissez un nom de destination qui n'est **pas déjà utilisé** par une autre liste du compte. Si une liste portant exactement ce nom existe, QUANTI: l'adopte et écrit dedans.
{% endhint %}

**Modes de synchronisation :**

| Mode | Comportement |
|---|---|
| `mirror` (par défaut) | Synchronisation complète : les membres ajoutés dans la source sont ajoutés à la liste ; les membres retirés de la source sont retirés de la liste |
| `add_only` | Ajout : les nouveaux membres sont ajoutés, les membres existants ne sont jamais retirés |
| `remove_only` | Retrait uniquement : les membres présents dans la source sont retirés de la liste |

**Champs :**

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `user_id` | STRING | ✅ | Identifiant interne de l'utilisateur, utilisé comme clé de déduplication lors de la synchronisation de l'audience. Il n'a pas besoin de correspondre à un identifiant Google. |
| `email` | STRING | - | Adresse e-mail sous sa forme brute : QUANTI: la normalise (minuscules, suppression des espaces, suppression des points et du suffixe plus pour Gmail) puis la hache en SHA-256. Fournissez au moins l'e-mail ou le téléphone pour un taux de correspondance utile. |
| `phone_number` | STRING | - | Numéro de téléphone (tout format) : QUANTI: le normalise au format E.164 (région par défaut : FR) puis le hache en SHA-256. |
| `first_name` | STRING | - | Prénom : QUANTI: le passe en minuscules, supprime les espaces en début et en fin, conserve les accents, puis le hache en SHA-256. |
| `last_name` | STRING | - | Nom : QUANTI: le passe en minuscules, supprime les espaces en début et en fin, conserve les accents, puis le hache en SHA-256. |
| `country_code` | STRING | - | Code pays ISO 3166-1 alpha-2 (`FR`, `US`…). Envoyé en clair, utilisé avec le code postal pour la correspondance par adresse. |
| `postal_code` | STRING | - | Code postal. Envoyé en clair, utilisé pour la correspondance par adresse. |
| `consent_ad_user_data` | STRING | - | Signal de consentement DMA. Valeurs acceptées : `granted`, `denied` (ainsi que `true`/`false`, `1`/`0`). Requis pour les audiences de l'EEE : les membres sans consentement accordé peuvent être exclus par Google. |
| `consent_ad_personalization` | STRING | - | Signal de consentement DMA pour la personnalisation. Mêmes valeurs. Requis pour le remarketing dans l'EEE. |

{% hint style="info" %}
Pour maximiser le taux de correspondance, fournissez au moins l'**e-mail** combiné au **prénom**, au **nom** et au **code pays**. Le taux de correspondance est généralement de 40 à 70 % sur les listes CRM B2C, et plus faible sur les listes B2B.

La taille minimale d'audience pour diffuser une campagne est de **1 000 membres correspondants**.
{% endhint %}

***

## Consentement et DMA (utilisateurs européens)

Pour les utilisateurs de l'Espace économique européen (EEE), Google exige un **signal de consentement** avec chaque événement de conversion ou chaque membre d'audience. QUANTI: transmet ce signal **ligne par ligne** via deux champs facultatifs, disponibles sur tous les types de push (sauf Conversion Adjustments) :

| Champ | Valeurs acceptées | Signification |
|---|---|---|
| `consent_ad_user_data` | `granted`, `true`, `1`, `yes` / `denied`, `false`, `0`, `no` | Consentement à l'envoi des données de cet utilisateur à Google |
| `consent_ad_personalization` | idem | Consentement à l'utilisation de ces données pour des annonces personnalisées |

Si une valeur est absente ou non reconnue, le champ est **omis** de la charge utile : QUANTI: ne déduit jamais le consentement.

La source naturelle de ces colonnes est votre connecteur **QUANTI: Tag Analytics** (colonnes `ad_user_data` / `ad_personalization` issues de Consent Mode v2), ou l'export de votre CMP si vous collectez le consentement côté serveur.

***

## Planification

| Paramètre | Options |
|---|---|
| **Fréquence** | Quotidienne (par défaut, à 3 h 00) |
| **Fenêtre de rattrapage** | 7 jours (par défaut) : les lignes des N derniers jours sont retraitées à chaque exécution |

{% hint style="info" %}
La fenêtre de rattrapage s'applique à **OCI, ECL et Customer Match**. Pour les **Conversion Adjustments**, elle couvre les ajustements dont l'`adjustment_date_time` se situe dans la fenêtre. La limite propre à Google pour les ajustements est de **90 jours** à compter de la conversion d'origine.
{% endhint %}

***

## Dépannage

<details>

<summary>L'authentification échoue avec "insufficient authentication scopes"</summary>

Le compte Google a été connecté auparavant sans le scope `datamanager` (requis pour OCI, ECL et Customer Match). Vous devez renouveler l'autorisation du connecteur : allez dans l'onglet **Settings** du connecteur, déconnectez-vous, puis reconnectez-vous avec le même compte Google. La nouvelle fenêtre d'autorisation inclura les deux scopes.

</details>

<details>

<summary>Les lignes OCI / ECL sont rejetées avec "CUSTOMER_NOT_ALLOWLISTED_FOR_THIS_FEATURE"</summary>

Cette erreur apparaît lorsque le compte a été créé après le 15 juin 2026 et n'est pas encore provisionné sur la Data Manager API. Contactez le support de QUANTI: : le projet Data Manager API doit être activé pour votre client OAuth.

</details>

<details>

<summary>ECL échoue avec "DESTINATION_ACCOUNT_ENHANCED_CONVERSIONS_TERMS_NOT_SIGNED"</summary>

Le compte Google Ads n'a pas accepté les conditions d'utilisation Enhanced Conversions for Leads. Dans l'interface de Google Ads : **Goals → Conversions → Settings → Enhanced conversions for leads → Turn on**. Cette étape se fait une seule fois par compte et ne peut pas être réalisée via l'API.

</details>

<details>

<summary>La valeur de conversion apparaît dans Google Ads mais le Smart Bidding ne réagit pas</summary>

Vérifiez que : (1) l'action de conversion est réglée sur **Include in conversions** dans Google Ads, (2) le type de l'action correspond à votre stratégie d'enchères (chiffre d'affaires ou marge), (3) le volume est suffisant : le Smart Bidding a besoin d'au moins 30 à 50 conversions par mois pour apprendre. Les conversions hors ligne peuvent mettre de 24 à 48 heures à apparaître dans les rapports.

</details>

<details>

<summary>La liste Customer Match est créée mais le taux de correspondance est de 0 % ou très faible</summary>

Causes fréquentes : (1) l'audience compte moins de 1 000 lignes, or Google impose un minimum pour des raisons de confidentialité ; (2) un seul champ de données personnelles est mappé : combinez l'e-mail avec le nom et le pays pour de meilleurs résultats ; (3) les e-mails gmail.com ne sont pas reconnus parce que la règle de normalisation (suppression des points) n'a pas été appliquée : QUANTI: s'en charge automatiquement, mais vérifiez que les données source ne sont pas déjà hachées.

</details>

<details>

<summary>Conversion Adjustment rejeté avec "CONVERSION_NOT_FOUND"</summary>

L'`order_id` de la ligne d'ajustement ne correspond à aucune conversion déjà importée. Vérifiez que : (1) l'`order_id` est identique à celui envoyé dans l'import OCI d'origine (correspondance exacte de la chaîne, sensible à la casse) ; (2) la conversion d'origine a bien été importée (consultez les journaux d'exécution du connecteur) ; (3) le nom de ressource de la `conversion_action` correspond à celui d'origine.

</details>

<details>

<summary>Besoin d'aide ?</summary>

Contactez le support de QUANTI: à l'adresse support@quanti.io ou consultez notre documentation sur https://www.quanti.io/learn/fr

</details>

### destination_name : nommer la destination

Pour un push Customer Match, c'est le nom exact de la liste d'utilisateurs Google Ads que QUANTI: crée à la première synchronisation, à raison d'une liste par push. Pour les pushs de conversions (OCI, Enhanced Conversions for Leads, Adjustments), ce n'est qu'un libellé interne à QUANTI:.

**Où le trouver**

C'est vous qui le choisissez. Saisissez-le avant la première synchronisation : c'est à ce moment que la liste est créée sous ce nom. Une fois la liste créée, QUANTI: la suit par son identifiant : renommez-la donc directement dans Google Ads (Tools → Audience manager) si nécessaire, la synchronisation continue de fonctionner. Après la première synchronisation, le nom est verrouillé ici : le modifier ne renommerait pas la liste dans Google Ads.

**Pourquoi c'est important**

Réutiliser le nom d'une liste qui existe déjà dans le compte Google Ads, que vous l'ayez créée à la main ou qu'elle appartienne à un autre push. QUANTI: adopte alors cette liste et écrit dedans : deux audiences se retrouvent mélangées dans une seule liste et, avec le mode de synchronisation mirror, chaque push retire les membres de l'autre. Choisissez un nom qui n'est utilisé nulle part dans le compte.

### ad_accounts : quel compte client sélectionner

Le compte client Google Ads (et non le compte administrateur) dans lequel les conversions sont enregistrées et les listes Customer Match sont créées.

**Où le trouver**

La liste affiche les comptes clients gérés par le MCC choisi à l'étape précédente. L'identifiant à 10 chiffres est affiché en haut à droite de Google Ads lorsque vous êtes dans le compte.

**Pourquoi c'est important**

Sélectionner plusieurs comptes dans un même connecteur. Seul le premier compte sélectionné reçoit des données : toutes les conversions et toutes les audiences y sont envoyées, et une action de conversion appartenant à un autre compte est rejetée par Google. Créez un connecteur par compte client.

### conversion_action : Conversion action

Indique à Google Ads sur quelle action de conversion chaque ligne est enregistrée. Le champ est lu ligne par ligne : un même push peut donc alimenter plusieurs actions de conversion du même compte.

**Où le trouver**

Dans Google Ads : Goals → Conversions → Summary → cliquez sur l'action ; son identifiant numérique figure dans l'URL de la page (ctId=…). Mettez dans votre colonne source soit cet identifiant, soit le nom de ressource complet customers/{customer_id}/conversionActions/{id}.

**Pourquoi c'est important**

Mettre le nom affiché de l'action (par exemple "Offline purchase") à la place de son identifiant : toutes les lignes sont rejetées. Second piège : le Customer ID écrit dans le nom de ressource est ignoré. Les lignes vont toujours vers le compte client du connecteur : une action de conversion appartenant à un autre compte est donc rejetée elle aussi.

### consent_ad_user_data : Consent - Ad User Data

Le signal de consentement de l'EEE (DMA) qui autorise Google à recevoir les données de cet utilisateur, envoyé ligne par ligne avec chaque conversion ou chaque membre d'audience.

**Où le trouver**

La colonne ad_user_data du connecteur QUANTI: Tag Analytics (Consent Mode v2), ou la colonne correspondante de l'export de votre CMP si vous collectez le consentement côté serveur.

**Pourquoi c'est important**

Mapper une colonne dont les valeurs ne sont pas reconnues. Seules granted / true / 1 / yes et denied / false / 0 / no sont comprises ; toute autre valeur ("accepted", "oui", "opt-in"…) est écartée sans avertissement et la ligne part sans signal de consentement, exactement comme si le champ n'était pas mappé. Les données de l'EEE peuvent alors être inutilisables par Google. Vérifiez vos valeurs avant de mapper.

### consent_ad_personalization : Consent - Ad Personalization

Le signal de consentement de l'EEE (DMA) qui autorise Google à utiliser les données de cet utilisateur pour des annonces personnalisées, requis pour Customer Match et le remarketing dans l'EEE.

**Où le trouver**

La colonne ad_personalization du connecteur QUANTI: Tag Analytics (Consent Mode v2), ou l'export de votre CMP. Si votre CMP collecte un seul consentement couvrant les deux finalités, la même colonne peut alimenter les deux champs de consentement.

**Pourquoi c'est important**

Le laisser non mappé sur une audience Customer Match de l'EEE parce que Ad User Data est déjà mappé. Les deux signaux sont indépendants : sans celui-ci, aucun consentement de personnalisation n'est envoyé (QUANTI: ne le déduit jamais) et Google peut ne pas utiliser ces membres pour le ciblage. Mêmes règles de valeurs que pour Ad User Data : seules granted / true / 1 / yes et denied / false / 0 / no sont comprises, toute autre valeur est écartée sans avertissement.

### email : Email

Le principal identifiant que Google utilise pour faire correspondre un utilisateur (Customer Match) ou un lead (Enhanced Conversions for Leads). QUANTI: le normalise (minuscules, espaces supprimés et, pour gmail.com / googlemail.com, suppression des points et du +suffixe de la partie locale) puis le hache en SHA-256 avant l'envoi.

**Où le trouver**

Dans votre CRM ou votre table clients, sous sa forme brute et lisible.

**Pourquoi c'est important**

Mapper une colonne déjà hachée en SHA-256 tout en laissant Auto-hash activé : QUANTI: hache le hachage, Google ne reconnaît personne et le taux de correspondance tombe à zéro, sans aucune erreur. Mappez des e-mails bruts, ou désactivez Auto-hash pour ce champ si votre source ne contient que des valeurs hachées, en sachant que la normalisation Gmail ne sera alors pas appliquée.

### adjustment_type : Adjustment type

Ce qu'il faut faire d'une conversion déjà importée : RESTATEMENT modifie sa valeur, RETRACTION la supprime, ENHANCEMENT lui ajoute des données utilisateur.

**Où le trouver**

Une colonne de votre source calculée à partir de l'événement métier : remboursement partiel ou marge révisée → RESTATEMENT, remboursement total ou annulation → RETRACTION. L'ancienne valeur RESTATE_VALUE est acceptée comme alias de RESTATEMENT.

**Pourquoi c'est important**

Envoyer RESTATEMENT sans mapper Adjusted value : la ligne est rejetée, puisqu'une réévaluation sans nouvelle valeur ne ferait rien. Un remboursement total est une RETRACTION, pas un RESTATEMENT à 0.

### scopes : autorisations demandées à Google

QUANTI: demande deux scopes : adwords (Google Ads API : configuration du compte, listes Customer Match, Conversion Adjustments) et datamanager (Data Manager API : conversions hors ligne, Enhanced Conversions for Leads, membres Customer Match). Les deux sont requis.

**Où le trouver**

Connectez-vous avec un compte Google qui a accès au compte administrateur (MCC) et aux comptes clients vers lesquels vous enverrez des données.

**Pourquoi c'est important**

Réutiliser une autorisation Google accordée avant l'existence du scope datamanager : les pushs échouent avec "insufficient authentication scopes". Déconnectez puis reconnectez le même compte Google pour que l'écran de consentement inclue les deux scopes.

### enhanced_conversions_leads : Enhanced Conversions for Leads

Envoie les conversions de leads de votre CRM avec des données utilisateur hachées (e-mail, téléphone, nom, adresse), pour que Google puisse les rattacher au clic sur l'annonce même sans GCLID.

**Où le trouver**

Une table de leads ou d'opportunités de votre CRM, et une action de conversion de type Enhanced Conversions for Leads dans Google Ads (Goals → Conversions).

**Pourquoi c'est important**

Activer le push avant d'avoir accepté les conditions d'utilisation Enhanced Conversions for Leads dans Google Ads (Goals → Conversions → Settings) : tous les imports échouent avec DESTINATION_ACCOUNT_ENHANCED_CONVERSIONS_TERMS_NOT_SIGNED. Cette étape se fait une seule fois par compte et ne peut pas être réalisée via l'API.

### conversion_adjustments : Conversion Adjustments

Corrige une conversion déjà envoyée (remboursement, annulation, marge révisée) dans un délai de 90 jours, retrouvée grâce au même identifiant de commande et à la même action de conversion que l'import d'origine.

**Où le trouver**

Une table de remboursements ou de statuts de commande, jointe aux identifiants de commande que vous envoyez déjà via un push de conversions hors ligne.

**Pourquoi c'est important**

Le configurer sur un compte Google Ads créé récemment. Les Adjustments passent encore par l'ancien service d'import de Google Ads, que Google a fermé aux nouvelles intégrations le 15 juin 2026 : seuls les comptes inscrits sur la liste d'autorisation avant cette date peuvent l'utiliser, les autres voient toutes leurs lignes rejetées. Vérifiez auprès du support de QUANTI: avant de construire la source.

### customer_match : Customer Match

Maintient une liste d'utilisateurs Google Ads synchronisée avec une audience de votre data warehouse (une liste par push, nommée d'après le nom de destination du push) pour le ciblage, l'exclusion ou les signaux Performance Max.

**Où le trouver**

Une table avec une ligne par utilisateur et au moins un identifiant (e-mail, téléphone, ou nom + pays + code postal). En mode mirror, les utilisateurs qui quittent la table sont retirés de la liste à la synchronisation suivante.

**Pourquoi c'est important**

S'attendre à ce que la liste soit utilisable tout de suite avec une petite audience : Google ne diffuse une liste Customer Match qu'à partir de 1 000 membres correspondants, et fait généralement correspondre de 40 à 70 % d'une liste B2C. Une table de 1 500 lignes peut donc rester inutilisable. Envoyez plusieurs identifiants par utilisateur pour augmenter le taux de correspondance.

### phone_number : Phone number

Un second identifiant qui augmente le taux de correspondance (Customer Match, Enhanced Conversions for Leads). QUANTI: le normalise au format international E.164 (+33612345678) puis le hache en SHA-256. Un numéro sans indicatif de pays est lu comme un numéro français.

**Où le trouver**

Dans votre CRM ou votre table de leads. Privilégiez le format international (+CC…) dès que votre base contient des numéros non français.

**Pourquoi c'est important**

Mapper une colonne de téléphone dont les valeurs ne peuvent pas être lues comme un numéro valide : numéros étrangers sans leur indicatif +pays, valeurs factices comme "0000000000", texte libre. TOUTE la ligne est alors écartée, e-mail compris, et pas seulement le téléphone. L'exécution signale ces lignes comme des échecs de transformation. Nettoyez la colonne, ou laissez le champ non mappé si votre couverture e-mail est bonne.
