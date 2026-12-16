---
description: 'Connectez Bling à QUANTI: en suivant notre guide de configuration.'
---

# Bling

{% hint style="info" %}
Synchronisez vos données de l'ERP Bling (commandes de vente, produits, contacts) dans votre data warehouse pour vos analyses e-commerce et opérationnelles.
{% endhint %}

***

## Prérequis

* Un compte Bling.

***

## Authentification

Le connecteur utilise **OAuth 2.0**. Vous autorisez QUANTI: une seule fois depuis l'écran de configuration ; aucune clé API à copier.

***

## Instructions de configuration

{% stepper %}
{% step %}
**Autorisez QUANTI: à accéder à Bling**

Cliquez sur **Continue with Bling** et autorisez QUANTI: sur votre compte Bling.
{% endstep %}

{% step %}
**Choisissez vos rapports**

Choisissez les rapports à activer.
{% endstep %}
{% endstepper %}

***

## Modèle de données

```mermaid
erDiagram
    pedidos_vendas {
        INTEGER id PK
        INTEGER numero
        DATE data
        INTEGER contato_id
        FLOAT total
    }
    contatos {
        INTEGER id PK
        STRING nome
        STRING tipo
    }
    produtos {
        INTEGER id PK
        STRING codigo
        FLOAT preco
    }
    contatos ||--o{ pedidos_vendas : "places"
```

***

## Rapports disponibles

### Sales Orders

Commandes de vente quotidiennes avec le contact, le statut, les montants et les données d'expédition.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` | INTEGER | Identifiant interne Bling de la commande (clé primaire) |
| `numero` | INTEGER | Numéro séquentiel de la commande de vente |
| `numero_loja` | STRING | Numéro de la commande dans la boutique externe |
| `data` | DATE | Date de la commande (YYYY-MM-DD) |
| `data_saida` | DATE | Date de départ / d'expédition (YYYY-MM-DD) |
| `data_prevista` | DATE | Date de livraison prévue (YYYY-MM-DD) |
| `contato_id` | INTEGER | Identifiant du client / contact |
| `contato_nome` | STRING | Nom du client / contact |
| `contato_numero_documento` | STRING | Numéro de document CPF ou CNPJ du client |
| `situacao_id` | INTEGER | Identifiant du statut de la commande |
| `situacao_valor` | INTEGER | Valeur numérique du statut de la commande |
| `loja_id` | INTEGER | Identifiant de la boutique à laquelle la commande appartient |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `total_produtos` | FLOAT | Somme des montants de toutes les lignes de la commande, avant remises et frais de port |
| `total` | FLOAT | Montant total de la commande, frais de port et remises inclus |
| `desconto_valor` | FLOAT | Montant ou pourcentage de la remise appliquée à la commande |
| `transporte_frete` | FLOAT | Frais de port de la commande |
| `tributacao_total_icms` | FLOAT | Montant total de la taxe ICMS |
| `tributacao_total_ipi` | FLOAT | Montant total de la taxe IPI |
| `taxas_taxa_comissao` | FLOAT | Taux de commission (%) |
| `taxas_custo_frete` | FLOAT | Frais de port issus des frais de la marketplace |
| `taxas_valor_base` | FLOAT | Valeur de base utilisée pour calculer la commission |

### Contacts

Liste des contacts clients et fournisseurs, avec les informations d'adresse et de document.

| Colonne | Type | Description |
|---|---|---|
| `id` | INTEGER | Identifiant interne Bling du contact (clé primaire) |
| `nome` | STRING | Nom complet du contact |
| `codigo` | STRING | Code interne du contact |
| `situacao` | STRING | Statut du contact : A=Active, I=Inactive |
| `numero_documento` | STRING | Numéro de document CPF (particuliers) ou CNPJ (entreprises) |
| `telefone` | STRING | Numéro de téléphone |
| `celular` | STRING | Numéro de téléphone mobile |
| `email` | STRING | Adresse e-mail du contact |
| `tipo` | STRING | Type de personne : F=Individual, J=Company |
| `fantasia` | STRING | Nom commercial (pour les entreprises) |
| `municipio` | STRING | Ville du contact |
| `uf` | STRING | Abréviation de l'État (par exemple SP, RJ) |

### Products

Catalogue de produits avec les prix, les dimensions, les niveaux de stock et la catégorie.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` | INTEGER | Identifiant interne Bling du produit (clé primaire) |
| `nome` | STRING | Nom du produit |
| `codigo` | STRING | SKU / code interne du produit |
| `tipo` | STRING | Type de produit : P=Product, S=Service, E=Composition |
| `situacao` | STRING | Statut du produit : A=Active, I=Inactive |
| `formato` | STRING | Format du produit : S=Simple, C=With variations, V=Variation |
| `unidade` | STRING | Unité de mesure (par exemple UN, KG, CX) |
| `peso_liquido` | FLOAT | Poids net en kilogrammes |
| `peso_bruto` | FLOAT | Poids brut en kilogrammes |
| `gtin` | STRING | Code-barres GTIN/EAN |
| `marca` | STRING | Marque du produit |
| `descricao_curta` | STRING | Description courte du produit |
| `categoria_id` | INTEGER | Identifiant de la catégorie du produit |
| `estoque_minimo` | FLOAT | Seuil de stock minimum |
| `estoque_maximo` | FLOAT | Seuil de stock maximum |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `preco` | FLOAT | Prix de vente du produit |
| `estoque_saldo_virtual_total` | FLOAT | Solde total du stock virtuel, tous entrepôts confondus |

***

## Planification

| Paramètre | Valeur par défaut | Options |
|---|---|---|
| **Fréquence** | Quotidienne | Quotidienne, hebdomadaire, mensuelle |
| **Heure de synchronisation** | 6 h 00 | - |
| **Fenêtre de rattrapage** | 1 jour | 1, 3, 5, 7, 14 ou 30 jours |
| **Chargement de l'historique** | Tout l'historique | Tout l'historique |

***

## Notes

* Les noms de colonnes conservent les noms de champs d'origine de l'API Bling, en portugais.
* Contacts et Products sont chargés en mode append : chaque synchronisation ajoute de nouvelles lignes, si bien que le même contact ou le même produit peut apparaître plusieurs fois.
