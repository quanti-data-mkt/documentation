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

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 3 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

## Tables de dimensions

### Contacts

Liste des contacts clients et fournisseurs avec adresse et informations de document.

Table: `contatos`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | Identifiant interne Bling du contact |
| `nome` | STRING | Nom complet du contact |
| `codigo` | STRING | Code interne du contact |
| `situacao` | STRING | Statut du contact : A=Actif, I=Inactif |
| `numero_documento` | STRING | Numéro de document CPF (particuliers) ou CNPJ (entreprises) |
| `telefone` | STRING | Numéro de téléphone |
| `celular` | STRING | Numéro de téléphone mobile |
| `email` | STRING | Adresse e-mail du contact |
| `tipo` | STRING | Type de personne : F=particulier, J=entreprise |
| `fantasia` | STRING | Nom commercial (pour les entreprises) |
| `municipio` | STRING | Ville du contact |
| `uf` | STRING | Abréviation de l'État (par ex. SP, RJ) |

</details>

### Products

Catalogue produits avec prix, dimensions, niveaux de stock et catégorie.

Table: `produtos`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | Identifiant interne Bling du produit |
| `nome` | STRING | Nom du produit |
| `codigo` | STRING | SKU / code interne du produit |
| `tipo` | STRING | Type de produit : P=produit, S=service, E=composition |
| `situacao` | STRING | Statut du produit : A=actif, I=inactif |
| `formato` | STRING | Format du produit : S=simple, C=avec variations, V=variation |
| `unidade` | STRING | Unité de mesure (par exemple UN, KG, CX) |
| `peso_liquido` | FLOAT | Poids net en kilogrammes |
| `peso_bruto` | FLOAT | Poids brut en kilogrammes |
| `gtin` | STRING | Code-barres GTIN/EAN |
| `marca` | STRING | Marque du produit |
| `descricao_curta` | STRING | Description courte du produit |
| `categoria_id` | INTEGER | Identifiant de la catégorie du produit |
| `estoque_minimo` | FLOAT | Seuil de stock minimal |
| `estoque_maximo` | FLOAT | Seuil de stock maximal |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `preco` | FLOAT | Prix soldé du produit |
| `estoque_saldo_virtual_total` | FLOAT | Solde total du stock virtuel, tous entrepôts confondus |

</details>

## Tables de faits

### Sales Orders

Commandes de vente quotidiennes avec contact, statut, montants et données de livraison.

Table: `pedidos_vendas`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | Identifiant interne Bling de la commande |
| `numero` | INTEGER | Numéro séquentiel de la commande client |
| `numero_loja` | STRING | Numéro de commande dans la boutique externe |
| `data` | DATE | Date de la commande (YYYY-MM-DD) |
| `data_saida` | DATE | Date de départ / d'expédition (YYYY-MM-DD) |
| `data_prevista` | DATE | Date de livraison prévue (YYYY-MM-DD) |
| `contato_id` | INTEGER | Identifiant du client / contact |
| `contato_nome` | STRING | Nom du client / contact |
| `contato_numero_documento` | STRING | Numéro de document CPF ou CNPJ du client |
| `situacao_id` | INTEGER | Identifiant du statut de la commande |
| `situacao_valor` | INTEGER | Valeur numérique du statut de la commande |
| `loja_id` | INTEGER | Identifiant de la boutique à laquelle appartient la commande |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `total_produtos` | FLOAT | Somme des montants de toutes les lignes de commande avant remises et frais de port |
| `total` | FLOAT | Montant total de la commande, frais de port et remises compris |
| `desconto_valor` | FLOAT | Montant ou pourcentage de remise appliqué à la commande |
| `transporte_frete` | FLOAT | Frais de transport de la commande |
| `tributacao_total_icms` | FLOAT | Montant total de la taxe ICMS |
| `tributacao_total_ipi` | FLOAT | Montant total de la taxe IPI |
| `taxas_taxa_comissao` | FLOAT | Taux de commission (%) |
| `taxas_custo_frete` | FLOAT | Frais de transport issus des frais de la marketplace |
| `taxas_valor_base` | FLOAT | Valeur de base utilisée pour calculer la commission |

</details>

<!-- End of the pre-built reports -->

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
