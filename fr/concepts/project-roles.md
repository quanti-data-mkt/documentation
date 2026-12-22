# Rôles et autorisations

Chaque projet QUANTI: comporte trois rôles distincts : `owner`, `admin` et `user`. Les rôles déterminent ce que chaque membre peut voir et faire dans un projet.

***

## Matrice des autorisations

| Action | owner | admin | user |
|---|:---:|:---:|:---:|
| Voir le projet | ✅ | ✅ | ✅ |
| Voir les membres du projet | ✅ | ✅ | ✅ |
| Voir ses propres autorisations | ✅ | ✅ | ✅ |
| Accéder au data warehouse (schéma, datasets, tables) | ✅ | ✅ | ✅ |
| Interroger les données avec votre assistant IA (serveur MCP) | ✅ | ✅ | ✅ |
| Modifier le contexte IA du projet | ✅ | ✅ | ✅ |
| Inviter un membre | ✅ | ✅ | ❌ |
| Changer le rôle d'un membre | ✅ | ✅ | ❌ |
| Retirer un membre | ✅ | ✅ | ❌ |
| Modifier les paramètres du projet | ✅ | ❌ | ❌ |
| Modifier la configuration BigQuery | ✅ | ❌ | ❌ |
| Modifier le budget DWH | ✅ | ❌ | ❌ |
| Supprimer le projet | ✅ | ❌ | ❌ |

***

## Description des rôles

**`owner`**

L'owner a le contrôle total du projet, y compris la configuration, les paramètres de facturation et la gestion des membres. Un projet doit toujours compter au moins un owner : le dernier owner ne peut être ni rétrogradé ni retiré. Seul un owner peut promouvoir un autre membre au rôle `owner` ; les admins ne peuvent inviter des membres qu'en tant que `admin` ou `user`.

**`admin`**

Les admins peuvent gérer l'équipe (inviter, changer les rôles, retirer des membres), mais ne peuvent ni modifier les paramètres au niveau du projet ni supprimer le projet. Ce rôle convient aux responsables d'équipe qui doivent intégrer des collègues sans disposer d'un accès complet à la plateforme.

**`user`**

Les users ont un accès en lecture seule au projet et à ses données. Ils peuvent interroger le data warehouse, y compris depuis leur propre assistant IA par le serveur MCP QUANTI:, mais ne peuvent ni gérer les membres ni modifier le moindre paramètre. Ce rôle convient aux analystes et aux parties prenantes qui consomment les données sans administrer le projet.

***

## Cycle de vie d'une invitation

Lorsqu'un membre est invité dans un projet, l'invitation passe par les états suivants :

```
pending → success (accepted)
       → refused (declined)
```

La personne invitée reçoit un e-mail transactionnel au moment de l'invitation. Une fois l'invitation acceptée :

- Si le projet utilise un **Managed BigQuery**, le nouveau membre est automatiquement ajouté à la politique IAM GCP avec le rôle `roles/bigquery.admin`.
- Lorsqu'un membre est retiré, son accès IAM GCP est **révoqué avant que la suppression** ne soit enregistrée. Si la révocation GCP échoue, la suppression n'a pas lieu.

***

## Limites selon l'offre

Le nombre de membres par projet dépend de l'offre associée au Billing Account du projet. Cette limite est vérifiée à chaque invitation. Contactez votre account manager QUANTI: pour ajuster votre offre si nécessaire.
