---
description: 'Connectez Pinterest à QUANTI: en suivant notre guide de configuration.'
---

# Pinterest

<a href="https://dbdiagram.io/e/68e7ba6bd2b621e42211ab2b/68e7be77d2b621e422129949" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Prérequis

Avant de connecter Pinterest Ads à QUANTI:, assurez-vous de disposer des éléments suivants :

* **Compte Pinterest Business** : un compte Pinterest Business avec des campagnes publicitaires actives
* **Accès au compte publicitaire** : un accès Admin ou Analyst au ou aux comptes publicitaires Pinterest que vous souhaitez connecter
* **Campagnes actives** : au moins une campagne publicitaire active ou passée, pour récupérer des données de performance
* **Accès à l'API** : l'accès à l'API doit être activé sur votre compte Pinterest (il est accordé automatiquement aux comptes Business)

***

## Instructions de configuration

{% stepper %}
{% step %}
**Autorisez la connexion Pinterest**

* Cliquez sur **Connect to Pinterest**
* Vous serez redirigé vers la page d'autorisation de Pinterest
* Connectez-vous avec les identifiants de votre compte Pinterest Business
* Passez en revue les autorisations demandées et acceptez-les :
  * See all of your advertising data, including ads, ad groups, campaigns etc
  * Afficher vos comptes utilisateurs et vos abonnés
* Cliquez sur **Allow** pour accorder l'accès
{% endstep %}

{% step %}
**Informations du connecteur**

* **Connector Name** : définissez un nom unique pour votre connecteur
* **Dataset ID** : indiquez l'identifiant du dataset BigQuery où les tables seront créées
  * Le dataset sera créé automatiquement s'il n'existe pas
* Cliquez sur **Next**
{% endstep %}

{% step %}
**Sélectionnez le ou les comptes**

* Sélectionnez le ou les comptes que QUANTI: doit connecter
* Vous pouvez sélectionner plusieurs comptes publicitaires pour suivre la performance de différents comptes
* Cliquez sur **Next**
{% endstep %}

{% step %}
**Sélectionnez les requêtes**

* Passez en revue les pre-built reports disponibles
* Toutes les tables sont sélectionnées par défaut : vous pouvez désélectionner celles dont vous n'avez pas besoin
* Cliquez sur **Next**
{% endstep %}

{% step %}
**Paramètres d'attribution** _(facultatif)_

Configurez la manière dont Pinterest attribue les conversions dans vos tables de rapport. Ces trois champs sont facultatifs : les laisser vides conserve le comportement actuel (les valeurs par défaut de l'API Pinterest s'appliquent).

| Champ | Paramètre d'API | Valeurs autorisées | Valeur par défaut |
|---|---|---|---|
| **Click Attribution Window** | `click_window_days` | 1 / 7 / 30 / 60 | 30 |
| **View Attribution Window** | `view_window_days` | 1 / 7 / 30 / 60 | 1 |
| **Conversion Report Time** | `conversion_report_time` | `TIME_OF_AD_ACTION` / `TIME_OF_CONVERSION` | `TIME_OF_AD_ACTION` |

{% hint style="warning" %}
**View Attribution Window ne peut pas dépasser Click Attribution Window.** Les combinaisons valides (clic, vue) sont : (60, 60) (60, 30) (60, 7) (60, 1) (30, 30) (30, 7) (30, 1) (7, 7) (7, 1) (1, 1).
{% endhint %}

{% hint style="info" %}
**Conversion Report Time** détermine la date utilisée pour rapporter les conversions :
* `TIME_OF_AD_ACTION` : la conversion est rapportée à la date à laquelle l'utilisateur a interagi avec l'annonce (valeur par défaut)
* `TIME_OF_CONVERSION` : la conversion est rapportée à la date à laquelle l'utilisateur a réalisé la conversion

Ces paramètres ne concernent que **Campaign Report**, **Ad Group Report** et **Pin Promotion Report**. Les tables d'historique et de dimensions ne sont pas concernées.
{% endhint %}
{% endstep %}

{% step %}
**Terminez la configuration**

* Définissez une fréquence de synchronisation et une fenêtre de rattrapage (lookback window)
* Cliquez sur **Save**
* Pour la première synchronisation, vous avez les options suivantes :
  * Activer la synchronisation automatique, pour des synchronisations récurrentes selon vos paramètres de synchronisation, en cliquant sur l'interrupteur
  * Lancer une récupération de l'historique en choisissant les dates souhaitées dans l'onglet des données historiques
  * Lancer immédiatement une synchronisation manuelle en cliquant sur le bouton **Sync now**
* Attendez la fin de la synchronisation
* Rendez-vous dans votre data warehouse pour vérifier que les tables sont alimentées
* Consultez le tableau de bord du connecteur pour connaître le statut de la synchronisation et les éventuelles erreurs
{% endstep %}
{% endstepper %}

***

## Pre-built reports

### Tables de dimensions (ajout uniquement, append-only)

* **Advertiser History** : attributs du compte annonceur, dont le nom, le pays, la devise, les autorisations et les horodatages
* **Campaign History** : configuration et attributs au niveau de la campagne, dont le statut, les plafonds de budget, les objectifs et la planification
* **Ad Group History** : configuration des groupes d'annonces, dont le nom, le statut, les paramètres de budget, les paramètres de ciblage et les objectifs d'optimisation
* **Pin Promotion History** : détails des Épingles sponsorisées, dont les spécifications créatives, les URL de destination et les paramètres de promotion
* **Pin History** : attributs éditoriaux et créatifs de l'Épingle associée à une annonce Pinterest : titre, description, texte alternatif, couleur dominante, type de création (REGULAR, VIDEO, CAROUSEL, MAX\_VIDEO, SHOPPING, COLLECTION, IDEA), tableau et indicateur de promotion. Se joint à `pin_promotion_history` via `pin_id`.
* **Pin Media** : métadonnées du média de l'Épingle : type (image / video / multi\_image), URL de l'image de couverture, durée de la vidéo (ms), dimensions et attributs des éléments d'Épingle Idée. Une ligne par Épingle.
* **Pin Media Image** : rendus d'image disponibles pour le média de l'Épingle, une ligne par `(pin_id, image_size_label)`. Fournit les URL directes des images pour chaque résolution (150x150, 400x300, 600x, 1200x, originaux), pour les afficher dans des tableaux de bord sans rappeler l'API.

### Tables de métriques (delete-insert sur `_quanti_date`)

Les métriques de conversion de ces tables reflètent la fenêtre d'attribution configurée au niveau du connecteur (voir Paramètres d'attribution ci-dessus).

* **Campaign Report** : métriques de performance quotidiennes agrégées au niveau de la campagne, dont les impressions, les clics, les dépenses et les conversions
* **Ad Group Report** : métriques de performance quotidiennes agrégées au niveau du groupe d'annonces, avec un suivi détaillé de l'engagement et des conversions
* **Pin Promotion Report** : métriques de performance quotidiennes au niveau de la promotion d'Épingle, dont les métriques vidéo, les sessions web et les calculs de ROAS

***

<a href="https://dbdiagram.io/e/68e7ba6bd2b621e42211ab2b/68e7be77d2b621e422129949" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

### conversion_report_time : le jour auquel vos conversions sont comptées

Pinterest enregistre deux dates pour chaque conversion : le jour où une personne a interagi avec votre annonce, et le jour où elle a finalisé l'achat ou l'inscription. Ce paramètre détermine auquel de ces deux jours vos conversions apparaissent dans vos rapports quotidiens.

**Où le trouver**

Deux options :

* **Time of ad action** (valeur par défaut de Pinterest) : la conversion est comptée le jour où la personne a cliqué sur votre annonce ou l'a vue. À privilégier pour juger les annonces de chaque jour au regard de leurs dépenses.
* **Time of conversion** : la conversion est comptée le jour où l'achat ou l'inscription a eu lieu. À privilégier pour retrouver les ventes quotidiennes de votre site.

Exemple : un clic le 3 mai, un achat de 80 € le 6 mai. Time of ad action affiche 1 conversion et 80 € le 3 mai. Time of conversion les affiche le 6 mai. Chaque conversion n'est comptée qu'une fois.

Si le champ reste vide, Pinterest applique Time of ad action.
