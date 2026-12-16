# Prestashop par API

<a href="https://dbdiagram.io/e/69a05484a3f0aa31e131c8fc/69a054e9a3f0aa31e131d5fd" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Prérequis

Avant de connecter PrestaShop à QUANTI:, vérifiez que vous disposez des éléments suivants :

* **Accès au Webservice PrestaShop** : l'API Webservice doit être activée dans votre back-office PrestaShop (**Advanced Parameters > Webservice**)
* **Clé API** : une clé API Webservice avec des autorisations de lecture sur les ressources nécessaires
* **Version de PrestaShop** : PrestaShop 1.7+ recommandé pour une compatibilité complète
* **URL de la boutique** : l'URL de base de votre boutique PrestaShop (par exemple `https://yourstore.com`)

***

## Instructions de configuration

{% stepper %}
{% step %}
#### Autorisez la connexion PrestaShop

* Cliquez sur **Connect to PrestaShop**
* Saisissez l'URL de votre boutique (par exemple `https://yourstore.com`)
* Saisissez votre clé API Webservice
* Cliquez sur **Connect** pour valider la connexion
{% endstep %}

{% step %}
#### Sélectionnez les pre-built reports

* Passez en revue les pre-built reports disponibles (voir la section ci-dessous pour le détail)
* Toutes les tables sont sélectionnées par défaut : vous pouvez désélectionner celles dont vous n'avez pas besoin
* Recommandé : gardez toutes les tables activées pour une analyse e-commerce complète
* Cliquez sur **Next**
{% endstep %}

{% step %}
#### **Terminez la configuration**

* Définissez une fréquence de synchronisation et une fenêtre de rattrapage (lookback window), puis cliquez sur save
* Pour la première synchronisation, vous avez les options suivantes :
  * Activer la synchronisation automatique pour des synchronisations récurrentes selon vos paramètres de synchronisation, en cliquant sur l'interrupteur
  * Lancer une récupération de l'historique en choisissant les dates souhaitées dans l'onglet des données historiques
  * Lancer une synchronisation manuelle immédiatement en cliquant sur le bouton Sync now
* Attendez la fin de la synchronisation. Rendez-vous ensuite dans votre data warehouse pour vérifier que les tables sont alimentées
* Consultez le tableau de bord du connecteur pour connaître l'état de la synchronisation et les éventuelles erreurs
{% endstep %}
{% endstepper %}

***

## Pre-built reports

### Dimensions

* **Carrier** : transporteurs, avec les modes de livraison, le mode de calcul des tarifs, les limites de poids et le statut actif/supprimé.
* **Cart\_rule** : règles de réduction et codes promo, avec les réductions en pourcentage ou en montant fixe, les indicateurs de livraison gratuite, les dates de validité et les limites d'utilisation.
* **Category** : arborescence hiérarchique de classification des produits, avec les relations parent-enfant, les noms et le statut d'activité.
* **Customer** : profils clients, avec les données démographiques, la date d'inscription, l'abonnement à la newsletter et le statut invité ou compte enregistré.
* **Product** : catalogue de produits, avec les noms, les références, les codes-barres (EAN13/UPC), les prix de base, les prix de gros, le poids et les associations aux catégories et aux fabricants.
* **Product\_variant** : détail au niveau de la déclinaison (variante/combinaison) de produit, avec le SKU, les codes-barres et l'impact sur le prix et le poids par rapport au produit parent.

### Faits

* **Order** : commandes, avec la ventilation financière complète : total des produits, livraison, réductions et montant réellement payé. Reliées au client et au transporteur.
* **Order\_line** : lignes de commande individuelles, avec les références produit, les quantités commandées/remboursées/retournées et les prix unitaires/totaux (TTC et HT).
* **Order\_cart\_rule** : table de jonction qui indique quelles règles de réduction ont été appliquées à chaque commande, avec les valeurs de réduction réelles.
* **Transaction** : transactions de paiement, avec les montants, le moyen de paiement, l'identifiant de transaction de la passerelle externe et le taux de conversion de la devise.

***

<a href="https://dbdiagram.io/e/69a05484a3f0aa31e131c8fc/69a054e9a3f0aa31e131d5fd" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>
