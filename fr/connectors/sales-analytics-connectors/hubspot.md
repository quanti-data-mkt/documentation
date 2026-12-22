---
description: 'Connectez Hubspot à QUANTI: en suivant notre guide de configuration.'
---

# Hubspot

<a href="https://dbdiagram.io/e/67aa29e6263d6cf9a0a7bd09/67aa2dd5263d6cf9a0a82d44" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Prérequis

Avant de connecter HubSpot à QUANTI:, assurez-vous de disposer des éléments suivants :

* **Accès à un compte HubSpot** : vous devez avoir accès à un compte [HubSpot](https://app.hubspot.com/login) avec les autorisations appropriées
* **Accès Super Admin ou Marketing/Sales Hub** : des autorisations suffisantes pour autoriser des applications tierces et accéder aux données du CRM
* **Données CRM actives** : au moins quelques contacts, transactions ou autres objets CRM dans votre compte HubSpot
* **Marketing Hub** (facultatif) : nécessaire pour accéder aux formulaires et aux données de soumission de formulaires

***

## Instructions de configuration

{% stepper %}
{% step %}
#### Autorisez la connexion à HubSpot

* Cliquez sur **Connect to HubSpot**
* Vous êtes redirigé vers la page d'autorisation de HubSpot
* Connectez-vous avec les identifiants de votre compte HubSpot
* Vérifiez et acceptez les autorisations demandées pour permettre à QUANTI: d'accéder à vos données HubSpot
* Sélectionnez le compte HubSpot que vous souhaitez connecter (si vous en avez plusieurs)
* Cliquez sur **Grant access** pour autoriser
{% endstep %}

{% step %}
#### Configurez le connecteur

* **Connector Name** : saisissez un nom unique pour ce connecteur (par exemple "HubSpot CRM - Production")
* **Dataset ID** : définissez l'identifiant du dataset BigQuery dans lequel les données seront stockées (il sera créé automatiquement s'il n'existe pas)
{% endstep %}

{% step %}
#### Sélectionnez les pre-built reports

* Passez en revue les pre-built reports disponibles (voir la section ci-dessous pour plus de détails)
* Sélectionnez les tables que vous souhaitez synchroniser :
  * **Core CRM** : Deals, Contacts, Leads (indispensable)
  * **Associations** : relations Deal-Contact et Lead-Contact (recommandé pour l'analyse des relations)
  * **Pipeline** : étapes du Deal Pipeline (recommandé pour l'analyse du tunnel de vente)
  * **Marketing** : Forms et Form Submissions (si vous utilisez HubSpot Marketing Hub)
* Cliquez sur **Next**
{% endstep %}

{% step %}
#### Terminez la configuration

* Définissez une fréquence de synchronisation et une fenêtre de rattrapage (lookback window)
* Pour la première synchronisation, vous disposez des options suivantes :
  * Activez la synchronisation automatique pour des synchronisations récurrentes selon vos paramètres, en cliquant sur le bouton à bascule
  * Lancez une récupération de l'historique en choisissant les dates souhaitées dans l'onglet des données historiques
  * Lancez immédiatement une synchronisation manuelle en cliquant sur le bouton **Sync now**
* Attendez la fin de la synchronisation, puis rendez-vous dans votre data warehouse pour vérifier que les tables sont alimentées
* Consultez le tableau de bord du connecteur pour connaître le statut de la synchronisation et les éventuelles erreurs
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 8 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

{% hint style="warning" %}
**Avertissement sur les schémas dynamiques** : certaines tables (Deals, Contacts, Leads) ont un schéma dynamique qui dépend des propriétés natives et personnalisées configurées dans votre compte HubSpot. Les champs réellement présents dans ces tables varient selon votre configuration HubSpot. Toutes les propriétés standard de HubSpot sont incluses, ainsi que toutes les propriétés personnalisées que vous avez créées.
{% endhint %}

### Contacts

La liste des contacts de votre compte HubSpot.

Table: `contacts`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `hubspot_id` (clé) | INTEGER | Identifiant du contact HubSpot |
| `archived` | BOOLEAN | Indique si le contact est archivé |

</details>

### Deal Contact Associations

La liste des associations entre deals et contacts.

Table: `deal_contact`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `deal_id` (clé) | INTEGER | Identifiant du deal issu de l'association |
| `contact_id` (clé) | INTEGER | Identifiant du contact issu de l'association |

</details>

### Deal Pipeline

Le pipeline et l'étape actuelle de vos deals.

Table: `deal_pipeline`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant unique du pipeline |
| `label` | STRING | Libellé d'affichage du pipeline |
| `display_order` | INTEGER | Ordre d'affichage du pipeline |
| `stage_id` (clé) | STRING | Identifiant unique de l'étape |
| `stage_label` | STRING | Libellé d'affichage de l'étape |
| `stage_display_order` | INTEGER | Ordre d'affichage de l'étape |

</details>

### Deals

La liste des deals de votre compte HubSpot.

Table: `deals`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `hubspot_id` (clé) | INTEGER | Identifiant du deal HubSpot |
| `archived` | BOOLEAN | Indique si le deal est archivé |

</details>

### Form Submissions

Événements de soumission de formulaire avec valeurs des champs et contexte de la page.

Table: `form_submissions`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `form_guid` (clé) | STRING | Identifiant unique du formulaire (clé étrangère vers la table forms) |
| `conversion_id` (clé) | STRING | Identifiant unique de l'envoi du formulaire |
| `submitted_at` | TIMESTAMP | Horodatage de soumission du formulaire |
| `values` | STRING | Valeurs des champs du formulaire soumises, sous forme de chaîne JSON |
| `page_url` | STRING | URL de la page où le formulaire a été envoyé |

</details>

### Forms

Configuration et métadonnées des formulaires marketing et non marketing.

Table: `forms`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `portal_id` | INTEGER | Identifiant du portail HubSpot |
| `guid` (clé) | STRING | Identifiant unique du formulaire |
| `name` | STRING | Nom du formulaire |
| `form_type` | STRING | Type du formulaire (marketing, non-marketing) |
| `created_at` | TIMESTAMP | Horodatage de création du formulaire |
| `updated_at` | TIMESTAMP | Horodatage de dernière mise à jour du formulaire |
| `is_published` | BOOLEAN | Indique si le formulaire est publié |
| `submit_text` | STRING | Texte affiché sur le bouton d'envoi |
| `redirect` | STRING | URL de redirection après envoi du formulaire |
| `captcha_enabled` | BOOLEAN | Indique si le CAPTCHA est activé |
| `deletable` | BOOLEAN | Indique si le formulaire peut être supprimé |
| `cloneable` | BOOLEAN | Indique si le formulaire peut être cloné |
| `editable` | BOOLEAN | Indique si le formulaire peut être modifié |

</details>

### Lead Contact Associations

La liste des associations entre leads et contacts.

Table: `lead_contact`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `lead_id` (clé) | INTEGER | Identifiant du lead issu de l'association |
| `contact_id` (clé) | INTEGER | Identifiant du contact issu de l'association |

</details>

### Leads

La liste des leads de votre compte HubSpot.

Table: `leads`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `hubspot_id` (clé) | INTEGER | Identifiant du lead HubSpot |
| `archived` | BOOLEAN | Indique si le lead est archivé |

</details>

<!-- End of the pre-built reports -->

## Dépannage

<details>

<summary>Problèmes de connexion</summary>

* Vérifiez que votre compte HubSpot dispose des autorisations nécessaires (Super Admin recommandé)
* Vérifiez que le compte est actif et non suspendu
* Assurez-vous d'autoriser avec le bon compte HubSpot si vous en avez plusieurs
* Essayez de déconnecter puis de reconnecter l'autorisation HubSpot
* Vérifiez que l'accès à l'API est activé dans les paramètres de votre compte HubSpot

</details>

<details>

<summary>Besoin d'aide ?</summary>

Contactez le support de QUANTI: à l'adresse [support@quanti.io](mailto:support@quanti.io) ou consultez notre documentation complète sur [www.quanti.io/learn/fr](https://www.quanti.io/learn/fr)

</details>

### hubId : quel portail HubSpot ce connecteur lit

Identifie le portail HubSpot (Hub ID) dont ce connecteur synchronise les données CRM. La même valeur est écrite dans la colonne adAccount de chaque ligne synchronisée.

**Où le trouver**

Dans HubSpot, le menu du compte en haut à droite affiche le Hub ID sous le nom de votre compte, et il apparaît dans toutes les URL de l'application (app.hubspot.com/contacts/<hubId>). QUANTI: le lit automatiquement dans le jeton renvoyé lors de l'autorisation : vous ne le saisissez jamais.

**Pourquoi c'est important**

Autoriser alors que votre navigateur est connecté à un autre portail (une sandbox, un portail partenaire ou d'agence, ou une seconde marque). L'écran de consentement lie silencieusement le connecteur à ce portail : la synchronisation réussit, les tables se remplissent, et l'écart n'apparaît que plus tard, sous la forme d'identifiants d'enregistrements inconnus et d'un Hub ID étranger dans la colonne adAccount. Connectez-vous au bon portail dans HubSpot avant de cliquer sur Continue with HubSpot. Changer de portail après coup revient à créer un nouveau connecteur, pas à modifier celui-ci.

### scopes : autorisations demandées lors de l'autorisation

L'ensemble des scopes HubSpot que demande QUANTI: (accès en lecture aux contacts, transactions, leads, entreprises et à leurs schémas, ainsi qu'aux formulaires et à business-intelligence).

**Où le trouver**

Ils sont listés sur l'écran de consentement HubSpot lorsque vous cliquez sur Continue with HubSpot, et ensuite dans HubSpot, à l'entrée QUANTI: de Settings → Integrations → Connected Apps.

**Pourquoi c'est important**

Laisser un utilisateur sans accès à Marketing Hub accorder le consentement. Le scope forms n'est pas accordé, et les rapports Forms et Form Submissions échouent avec un 403 à chaque exécution, tandis que les tables CRM continuent de se remplir normalement. Le connecteur semble en bon état et ces deux tables restent vides. Accordez l'accès avec un Super Admin dont le compte couvre tous les hubs que vous comptez lire.

### form-submissions : Form Submissions dépend de Forms

Synchronise les événements de soumission de formulaire (identifiant de conversion, horodatage de la soumission, URL de la page et valeurs des champs soumis) pour chaque formulaire de votre portail.

**Où le trouver**

Il se sélectionne dans la liste des rapports à l'étape des pre-built reports. Dans HubSpot, les mêmes données se trouvent sous Marketing → Forms, dans l'onglet des soumissions de chaque formulaire.

**Pourquoi c'est important**

Activer Form Submissions sans activer Forms. Les soumissions sont récupérées formulaire par formulaire, à partir des GUID de formulaires que le rapport Forms collecte pendant la même exécution : si Forms est désactivé, il n'y a pas de liste de GUID, l'exécution se termine quand même en succès et la table form_submissions reste vide. Gardez les deux activés : désactiver Forms plus tard a le même effet.

### lookback : ce que la fenêtre de rattrapage filtre réellement

Définit le nombre de jours en arrière que chaque synchronisation planifiée relit, afin que les enregistrements mis à jour après leur première synchronisation soient récupérés à nouveau.

**Où le trouver**

À la dernière étape de la configuration, à côté de la fréquence de synchronisation. Modifiable ensuite dans les paramètres de planification du connecteur.

**Pourquoi c'est important**

La lire comme une fenêtre sur la date de clôture ou la date de création. Le filtre porte sur hs_lastmodifieddate : une transaction créée l'an dernier et modifiée hier revient dans la synchronisation d'aujourd'hui, alors qu'une transaction clôturée hier et non modifiée depuis ne revient pas. Limite associée : l'API de recherche de HubSpot renvoie au maximum 10 000 enregistrements par fenêtre. Le connecteur découpe la fenêtre par dichotomie jusqu'à une minute, si bien qu'un workflow en masse ou un import CSV qui touche plus de 10 000 enregistrements dans la même minute laisse l'excédent non récupéré.
