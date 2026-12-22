---
description: 'Suivez notre guide de configuration pour envoyer des Custom Audiences depuis QUANTI: vers Meta (Facebook & Instagram Ads)'
---

# Meta Custom Audiences

{% hint style="info" %}
**Connecteur reverse** : ce connecteur envoie des données **depuis** votre data warehouse **vers** Meta. Il crée ou met à jour des Custom Audiences dans votre compte Meta Ads, pour le retargeting, l'exclusion ou comme base de Lookalike Audiences.

Pour envoyer des événements de conversion côté serveur (Conversions API / CAPI), utilisez plutôt le connecteur **Meta Pixel (Reverse)**.
{% endhint %}

***

## Prérequis

* Un compte **Meta Business Manager** ayant accès à au moins un compte publicitaire
* Le compte publicitaire doit disposer de l'autorisation `ads_management`
* Les données d'audience doivent être disponibles dans une table ou une vue de votre data warehouse QUANTI:, généralement via une **Semantic View** ou un connecteur source
* Au moins l'un des champs `email` ou `phone` doit être présent dans la table source pour que Meta puisse faire correspondre les utilisateurs

***

## Authentification

L'authentification utilise **Facebook OAuth2**. Pendant la configuration, vous êtes redirigé vers Meta pour autoriser QUANTI:.

Autorisations demandées : `ads_management`, `ads_read`, `business_management`, `leads_retrieval`.

***

## Instructions de configuration

{% stepper %}
{% step %}
**Autorisez votre compte Meta**

Cliquez sur **Continue with Facebook** et autorisez QUANTI: à accéder à votre compte Meta Business.
{% endstep %}

{% step %}
**Sélectionnez le ou les comptes publicitaires**

Saisissez un ou plusieurs **Ad Account IDs** dans lesquels les Custom Audiences seront créées. Le format attendu est `act_XXXXXXXXXX`, visible dans Meta Business Manager ou dans l'URL de votre compte publicitaire.

Vous pouvez connecter plusieurs comptes publicitaires depuis un seul connecteur : l'audience complète est envoyée à chacun d'eux, sous la forme d'une audience distincte par compte. Sélectionnez-les tous avant la première synchronisation : un compte ajouté plus tard ne reçoit que les utilisateurs ajoutés à partir de ce moment.
{% endstep %}

{% step %}
**Sélectionnez le type de push**

Sélectionnez le modèle **Custom Audience**. Il détermine le mode de synchronisation et les champs envoyés à Meta.
{% endstep %}

{% step %}
**Nommez votre connecteur**

Donnez au connecteur un nom unique, puis cliquez sur **Create**. La table source et le mapping des champs se configurent dans l'onglet **Mapping** après la création.
{% endstep %}
{% endstepper %}

***

## Modes de synchronisation

Trois modes de synchronisation sont disponibles, sélectionnés pour chaque modèle de push :

| Mode | Comportement |
|---|---|
| `mirror` | Synchronisation complète : les utilisateurs ajoutés dans la source sont ajoutés à l'audience ; les utilisateurs retirés de la source sont retirés de l'audience *(par défaut)* |
| `add_only` | Ajout uniquement : les nouveaux utilisateurs sont ajoutés, aucun retrait n'est effectué |
| `remove_only` | Retrait uniquement : les utilisateurs présents dans la source sont retirés de l'audience |

***

## Mapping des champs

Après la création du connecteur, configurez le mapping des champs dans l'onglet **Mapping** en reliant les colonnes de votre table source aux champs de destination suivants.

| Champ | Obligatoire | Description |
|---|---|---|
| `user_id` | **Oui** | Identifiant interne de l'utilisateur, utilisé comme clé de déduplication pour détecter les ajouts et les retraits d'une synchronisation à l'autre. Il n'est pas envoyé à Meta. |
| `email` | Non | Adresse e-mail de l'utilisateur. QUANTI: la normalise (minuscules, espaces supprimés) puis la hache en **SHA-256** avant l'envoi. |
| `phone` | Non | Numéro de téléphone de l'utilisateur. QUANTI: le normalise au format **E.164** (par exemple `+33612345678`, avec la région FR par défaut), puis le hache en **SHA-256** avant l'envoi. |

{% hint style="warning" %}
**Au moins l'un des champs `email` ou `phone` doit être mappé** pour que Meta puisse faire correspondre les utilisateurs. Fournir les deux maximise le taux de correspondance.

`user_id` est obligatoire dans tous les cas, en tant que clé de déduplication interne : il n'est jamais envoyé à Meta.
{% endhint %}

{% hint style="info" %}
**Le hachage est automatique.** QUANTI: applique la normalisation et le hachage SHA-256 avant que la moindre donnée ne quitte votre data warehouse. Vous n'avez pas besoin de hacher vos données au préalable.
{% endhint %}

***

## Planification

| Paramètre | Valeur par défaut |
|---|---|
| **Fréquence** | Quotidienne |
| **Heure de synchronisation** | 3 h 00 |
| **Fenêtre de rattrapage** | 7 jours |

***

## Notes

* Les Custom Audiences créées par QUANTI: sont visibles dans **Meta Ads Manager → Audiences**, nommées exactement d'après le **Destination name** du push (défini dans l'onglet **Mapping**), à raison d'une audience par compte publicitaire sélectionné. Choisissez un nom qui n'est pas déjà utilisé dans le compte publicitaire : une audience existante portant exactement ce nom est adoptée et alimentée
* Une fois créée, une audience est suivie par son identifiant : vous pouvez la renommer dans Meta Ads Manager sans casser la synchronisation
* La taille minimale d'audience pour activer une campagne est de **100 membres correspondants** (exigence de Meta)
* Des **Lookalike Audiences** peuvent être créées manuellement dans Meta Ads Manager à partir de n'importe quelle Custom Audience existante
* Meta applique ses propres politiques de confidentialité et de données : assurez-vous d'avoir obtenu le consentement approprié de vos utilisateurs avant d'envoyer leurs données
* Le mode `mirror` calcule la différence entre deux synchronisations à l'aide de `user_id` : assurez-vous que ce champ est stable et unique dans votre table source

***

## Dépannage

<details>

<summary>La taille de l'audience dans Meta Ads Manager est inférieure à celle attendue</summary>

Meta ne compte que les utilisateurs qu'il a pu faire correspondre avec son propre graphe. Le taux de correspondance dépend de la qualité et de la couverture des données personnelles fournies. Pour l'améliorer : fournissez à la fois l'e-mail et le téléphone lorsqu'ils sont disponibles, et vérifiez que les numéros de téléphone sont dans un format propre (QUANTI: les normalisera au format E.164).

</details>

<details>

<summary>Les utilisateurs ne sont pas retirés en mode `mirror`</summary>

Le mode `mirror` détecte les retraits en comparant la synchronisation en cours à la précédente à l'aide de `user_id`. Si les valeurs de `user_id` changent d'une exécution à l'autre (par exemple parce que la requête source n'est pas déterministe), les retraits peuvent ne pas être détectés correctement. Assurez-vous que `user_id` est un identifiant stable et unique d'une exécution à l'autre.

</details>

<details>

<summary>Besoin d'aide ?</summary>

Contactez le support de QUANTI: à l'adresse support@quanti.io ou consultez notre documentation sur https://www.quanti.io/learn/fr

</details>

### destination_name : nommer la Custom Audience

Le nom exact de la Custom Audience que QUANTI: crée dans Meta à la première synchronisation. Avec plusieurs comptes publicitaires, une audience est créée dans chaque compte, toutes sous ce nom. Les noms de plus de 60 caractères sont tronqués (limite de Meta).

**Où le trouver**

C'est vous qui le choisissez. Saisissez-le avant la première synchronisation : c'est à ce moment que l'audience est créée sous ce nom. Une fois l'audience créée, QUANTI: la suit par son identifiant : renommez-la donc directement dans Meta Ads Manager → Audiences si nécessaire, la synchronisation continue de fonctionner. Après la première synchronisation, le nom est verrouillé ici : le modifier ne renommerait pas l'audience dans Meta.

**Pourquoi c'est important**

Réutiliser le nom d'une audience qui existe déjà dans le compte publicitaire, que vous l'ayez créée à la main ou qu'elle appartienne à un autre push. QUANTI: adopte alors cette audience et écrit dedans : deux audiences se retrouvent mélangées et, avec le mode de synchronisation mirror, chaque push retire les membres de l'autre. Choisissez un nom qui n'est utilisé nulle part dans le compte publicitaire.

### ad_accounts : quels comptes publicitaires sélectionner

Les comptes publicitaires Meta qui reçoivent l'audience. Meta ne partage pas les Custom Audiences entre comptes publicitaires : QUANTI: envoie donc l'audience complète à chaque compte sélectionné, sous la forme d'une audience distincte dans chacun.

**Où le trouver**

Meta Business Manager → Business settings → Ad accounts, ou le paramètre act= dans l'URL d'Ads Manager. Le format est act_XXXXXXXXXX.

**Pourquoi c'est important**

Ajouter un compte publicitaire à un push qui a déjà été synchronisé. Chaque exécution n'envoie que les utilisateurs ajoutés ou retirés depuis la précédente : le nouveau compte ne reçoit donc jamais l'audience existante. Son audience ne récupère que les utilisateurs ajoutés à partir de ce moment et, lors des exécutions sans nouvel utilisateur, sa synchronisation remonte une erreur. Sélectionnez tous les comptes publicitaires avant la première synchronisation, ou créez un nouveau push pour le compte supplémentaire.

### email : Email

Le principal identifiant que Meta utilise pour faire correspondre un utilisateur. QUANTI: le normalise (minuscules, espaces supprimés) puis le hache en SHA-256 avant l'envoi. Contrairement à Google, Meta attend les adresses Gmail telles quelles : les points et le +suffixe sont conservés.

**Où le trouver**

Dans votre CRM ou votre table clients, sous sa forme brute et lisible.

**Pourquoi c'est important**

Mapper une colonne déjà hachée en SHA-256 tout en laissant Auto-hash activé : QUANTI: hache le hachage, Meta ne reconnaît personne et l'audience reste vide, sans aucune erreur. Mappez des e-mails bruts, ou désactivez Auto-hash pour ce champ si votre source ne contient que des valeurs hachées.

### phone : Phone

Un second identifiant qui augmente le taux de correspondance. QUANTI: le normalise au format international E.164 (+33612345678) puis le hache en SHA-256. Un numéro sans indicatif de pays est lu comme un numéro français.

**Où le trouver**

Dans votre CRM ou votre table clients. Privilégiez le format international (+CC…) dès que votre base contient des numéros non français.

**Pourquoi c'est important**

Mapper une colonne de téléphone dont les valeurs ne peuvent pas être lues comme un numéro valide : numéros étrangers sans leur indicatif +pays, valeurs factices comme "0000000000", texte libre. TOUTE la ligne est alors écartée, e-mail compris, et pas seulement le téléphone. L'exécution signale ces lignes comme des échecs de transformation. Nettoyez la colonne, ou laissez le champ non mappé si votre couverture e-mail est bonne.
