# Webhooks en temps réel

Les **webhooks en temps réel** vous permettent d'ingérer des événements depuis n'importe quel système tiers via un point d'entrée (endpoint) HTTPS dédié. QUANTI: génère automatiquement l'URL de réception, déduit le schéma à partir de votre premier payload de test et achemine les données directement vers votre data warehouse.

Cas d'usage typiques : événements CRM, alertes applicatives, formulaires web, notifications e-commerce, exports de plateformes tierces qui ne disposent pas d'un connecteur QUANTI: natif.

{% hint style="info" %}
Pour ingérer les données du tag de tracking web QUANTI:, utilisez les [tags de tracking](https://docs.quanti.io/track/tag-tracker) dans Track : ils gèrent nativement les sessions, l'attribution et le consentement.
{% endhint %}

***

## Fonctionnement

1. QUANTI: génère un **point d'entrée HTTPS unique** pour votre tenant
2. Vous configurez le webhook de votre source pour envoyer les payloads en POST ou en GET vers cette URL
3. À la réception du premier payload, QUANTI: **déduit automatiquement le schéma** (noms et types des champs)
4. Vous validez le schéma et le connecteur commence l'ingestion

Chaque payload reçu est inséré tel quel dans votre data warehouse, sans transformation. Les champs sont mappés directement depuis la structure JSON du payload.

***

## Configuration

{% stepper %}
{% step %}
### Nommez votre tenant

Donnez un nom à votre connecteur webhook (par exemple `crm-events`, `shop-notifications`). Ce nom sert de nom de table dans votre data warehouse et ne peut pas être modifié après la création. Choisissez un nom en minuscules, alphanumérique, avec des tirets comme séparateurs.
{% endstep %}

{% step %}
### Récupérez l'URL du point d'entrée

Une fois le connecteur créé, QUANTI: fournit une URL de point d'entrée HTTPS dédiée, au format :

```
https://webhook.quanti.io/<tenant-id>/<connector-slug>
```

Cette URL est propre à votre connecteur. Copiez-la et collez-la dans la configuration du webhook de votre système source.
{% endstep %}

{% step %}
### Envoyez un payload de test

Déclenchez un événement depuis votre source ou envoyez manuellement un payload JSON représentatif avec cURL ou Postman :

```bash
curl -X POST https://webhook.quanti.io/<your-endpoint> \
  -H "Content-Type: application/json" \
  -d '{
    "event": "order.created",
    "order_id": "12345",
    "amount": 99.90,
    "currency": "EUR",
    "customer": {
      "email": "user@example.com",
      "country": "FR"
    }
  }'
```

Une réponse `200 OK` confirme que le payload a été reçu. Si vous recevez un `400`, vérifiez que le corps est un JSON valide et que l'en-tête `Content-Type` vaut `application/json`.
{% endstep %}

{% step %}
### Validez le schéma déduit

QUANTI: affiche le schéma détecté à partir de votre premier payload. Vérifiez les noms et les types de champs déduits (STRING, NUMERIC, BOOLEAN, TIMESTAMP, RECORD…) et confirmez pour activer l'ingestion.

{% hint style="warning" %}
La déduction du schéma repose sur le **premier payload reçu**. Veillez à envoyer un payload représentatif contenant tous les champs que vous prévoyez de recevoir. Les champs facultatifs absents du premier payload seront ajoutés automatiquement lorsqu'ils apparaîtront dans les événements suivants, mais il est préférable de les inclure dès le départ.
{% endhint %}
{% endstep %}
{% endstepper %}

***

## Format de l'URL du point d'entrée

L'URL du point d'entrée générée par QUANTI: suit cette structure :

```
https://webhook.quanti.io/{tenant-id}/{connector-slug}
```

| Segment | Description |
|---|---|
| `tenant-id` | Identifiant unique de votre espace de travail QUANTI: |
| `connector-slug` | Le nom que vous avez donné au connecteur lors de la configuration |

L'URL est statique et ne change pas. Si vous devez changer le nom du connecteur, vous devez créer un nouveau connecteur.

***

## Format du payload

| Propriété | Valeur |
|---|---|
| Méthode HTTP | `POST` ou `GET` |
| Content-Type | `application/json` |
| Taille maximale du payload | 1 Mo |
| Encodage | UTF-8 |

**Objets imbriqués et tableaux**

QUANTI: prend en charge les structures JSON imbriquées. Par défaut :

- Les **objets imbriqués** sont aplatis en notation pointée (par exemple `customer.email`, `customer.country`)
- Les **tableaux de valeurs primitives** sont stockés sous forme de chaîne JSON dans une seule colonne STRING
- Les **tableaux d'objets** sont stockés dans une colonne RECORD (REPEATED) dans BigQuery

Si le comportement d'aplatissement ne correspond pas à vos besoins, vous pouvez le remplacer dans la configuration du schéma après la réception du premier payload.

***

## Gestion du schéma

### Ajout de nouveaux champs

Si votre source commence à envoyer un nouveau champ qui n'était pas présent dans le payload initial, QUANTI: ajoute automatiquement la colonne correspondante à la table du data warehouse. Aucune action n'est requise.

### Changement de type des champs

Les changements de type (par exemple un champ STRING qui devient NUMERIC) ne sont pas appliqués automatiquement, afin de ne pas casser les requêtes en aval. Si vous devez changer le type d'une colonne, contactez le support ou mettez à jour le schéma manuellement dans les paramètres du connecteur.

### Suppression de champs

Les colonnes ne sont jamais supprimées automatiquement de la table du data warehouse, même si un champ cesse d'apparaître dans les payloads. Les champs manquants produiront simplement des valeurs `NULL` dans ces lignes.

### Seuil minimal de présence des champs

QUANTI: applique un **seuil minimal de présence des champs** pour écarter les payloads incomplets ou mal formés. Un payload doit contenir au moins **30 % des champs définis dans le schéma** pour être accepté et écrit dans le data warehouse. Les payloads sous ce seuil sont ignorés silencieusement.

***

## Codes de réponse HTTP

| Code | Signification |
|---|---|
| `200 OK` | Payload reçu et mis en file d'attente pour ingestion |
| `400 Bad Request` | Le payload n'est pas un JSON valide ou le Content-Type est absent |
| `413 Payload Too Large` | Le payload dépasse la limite de 1 Mo |
| `503 Service Unavailable` | Problème temporaire d'ingestion côté QUANTI: : réessayez avec un délai croissant (backoff) |

{% hint style="info" %}
Votre système source doit être configuré pour réessayer sur les réponses `5xx`. QUANTI: renvoie `200` dès la réception, avant que le payload ne soit écrit dans le data warehouse : il n'y a donc aucun risque d'insertion en double lié aux nouvelles tentatives au niveau HTTP.
{% endhint %}

***

## Données dans le data warehouse

Chaque événement reçu génère une ligne dans votre table BigQuery. QUANTI: ajoute automatiquement les colonnes système suivantes :

| Colonne | Type | Description |
|---|---|---|
| `_quanti_received_at` | TIMESTAMP | Horodatage UTC de la réception par le point d'entrée QUANTI: |
| `_quanti_id` | STRING | Identifiant unique généré pour chaque événement (UUID v4) |

Toutes les autres colonnes correspondent aux champs de votre payload JSON. Les clés des objets imbriqués sont aplaties en noms de colonnes en notation pointée.

***

## Limites

- **Pas de fenêtre de rattrapage (lookback window)** : seuls les événements reçus après l'activation du connecteur sont stockés. Il n'y a pas de récupération des événements historiques.
- **Pas de déduplication** : si votre source peut envoyer plusieurs fois le même événement, des lignes identiques seront créées. Gérez l'idempotence dans votre pipeline en aval à l'aide de `_quanti_id`.
- **Pas de transformation** : les payloads sont écrits tels quels. Le renommage de champs, le filtrage ou l'enrichissement doivent être faits en aval, dans votre data warehouse.
- **Limite de débit** : QUANTI: accepte jusqu'à **500 événements par seconde** par connecteur. Contactez le support pour des besoins de débit supérieurs.
