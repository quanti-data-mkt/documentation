---
description: 'Configurez pas à pas un serveur de tagging server-side sur QUANTI: avec ce guide'
---

# Configurer le tagging server-side

Ce guide vous accompagne tout au long de la configuration : création du serveur dans QUANTI:, liaison avec votre conteneur serveur GTM, ajout des enregistrements DNS et remplacement du snippet sur votre site. Du début à la fin, comptez environ 30 minutes : l'étape DNS est la seule où vous devez attendre.

{% hint style="info" %}
**Prérequis**

* Un compte Google Tag Manager avec au moins un conteneur **Web** déjà déployé sur votre site.
* Un accès aux paramètres DNS de votre domaine (ou votre webmaster disponible).
* Un projet QUANTI: avec la fonctionnalité Server-side tagging activée.
{% endhint %}

***

## Étape 1 : créer un conteneur serveur GTM

Avant toute configuration dans QUANTI:, il vous faut un conteneur **serveur** dans Google Tag Manager. Si vous en avez déjà un, passez à l'[étape 2](#étape-2-configurer-le-serveur-dans-quanti).

{% stepper %}
{% step %}
**Ouvrez Google Tag Manager**

Rendez-vous sur [tagmanager.google.com](https://tagmanager.google.com) et sélectionnez votre compte.
{% endstep %}

{% step %}
**Créez un nouveau conteneur**

Cliquez sur **Create Container**, nommez-le (par exemple *Mon site - Serveur*) et sélectionnez **Server** comme plateforme cible.
{% endstep %}

{% step %}
**Choisissez le provisionnement manuel**

Lorsqu'on vous demande comment vous voulez provisionner le serveur, sélectionnez **Manually provision tagging server**. Google affiche alors une chaîne **Container Config** : un long bloc encodé qui ne ressemble en rien à un identifiant `GTM-XXXXXXX`.

Copiez-la maintenant. Vous la collerez dans QUANTI: à l'étape suivante.

{% hint style="warning" %}
**Container Config ≠ Container ID**. L'identifiant `GTM-XXXXXXX` affiché en haut de l'espace de travail n'est pas ce qu'il vous faut ici. Le Container Config est le bloc encodé complet, affiché uniquement pendant le provisionnement manuel. Si vous avez collé la mauvaise valeur, le serveur démarrera mais ne répondra rien d'utile.
{% endhint %}
{% endstep %}
{% endstepper %}

***

## Étape 2 : configurer le serveur dans QUANTI:

{% stepper %}
{% step %}
**Ouvrez Server-side tagging**

Dans votre projet QUANTI:, allez dans **Server-side tagging** et cliquez sur **New server**.
{% endstep %}

{% step %}
**Collez le Container Config**

Collez la chaîne que vous avez copiée depuis GTM. QUANTI: la stocke dans un coffre-fort de secrets et ne l'affiche plus jamais : il n'existe aucun moyen de la récupérer ensuite, gardez donc la page GTM ouverte jusqu'à ce que le serveur soit actif.
{% endstep %}

{% step %}
**Choisissez votre domaine de collecte**

Saisissez le sous-domaine que votre site utilisera pour joindre le serveur, par exemple `tag` pour obtenir `tag.yoursite.com`.

Quelques points à garder en tête :

* **Choisissez-le avec soin.** Le changer plus tard oblige à modifier le snippet sur chaque page.
* **Évitez les noms de tracking évidents** comme `gtm`, `analytics`, `sgtm`, `tracking` ou `collect`. Les bloqueurs de publicité tiennent des listes de ces sous-domaines. Un nom neutre ou propre à votre marque (`tag`, `s7b3`, `shop`) fonctionne mieux.
* **Il doit être sur votre propre domaine.** Un serveur qui tourne sur un domaine tiers est traité comme tiers par les navigateurs, ce qui lui retire tout son intérêt.
{% endstep %}

{% step %}
**Sélectionnez une région**

Choisissez la région la plus proche de la majorité de vos visiteurs. C'est le seul champ qui influe sur le temps de réponse, et il ne peut plus être modifié ensuite.
{% endstep %}

{% step %}
**Confirmez**

QUANTI: provisionne l'infrastructure et affiche les enregistrements DNS que vous devez ajouter.
{% endstep %}
{% endstepper %}

***

## Étape 3 : ajouter les enregistrements DNS

QUANTI: vous donne deux enregistrements à ajouter dans votre zone DNS : un **enregistrement A** et un **enregistrement AAAA**, qui font tous deux pointer le sous-domaine choisi vers des adresses IP fixes.

Ajoutez-les chez votre registrar ou votre fournisseur DNS, puis patientez. La propagation prend généralement quelques minutes ; elle peut parfois atteindre une heure.

{% hint style="info" %}
**Pourquoi A et AAAA, et jamais un CNAME ?**

Un CNAME qui pointe vers l'infrastructure de quelqu'un d'autre est détectable (uBlock Origin démasque les CNAME sur Firefox), et il fait dépendre votre mesure d'un nom qui ne vous appartient pas. Des enregistrements qui pointent directement vers des adresses IP gardent toute la chaîne à l'intérieur de votre domaine.

QUANTI: utilise des adresses IP fixes précisément pour rendre cela possible. Tous les fournisseurs ne le peuvent pas.
{% endhint %}

QUANTI: vérifie les enregistrements automatiquement. Une fois qu'ils se résolvent correctement, le serveur passe de **Pending DNS** à **Starting**, puis à **Active** (jusqu'à 15 minutes, le temps que l'image du conteneur s'initialise).

***

## Étape 4 : configurer votre conteneur serveur GTM

Maintenant que le serveur tourne, configurez GTM pour qu'il l'utilise correctement.

{% stepper %}
{% step %}
**Définissez l'URL du conteneur serveur**

Dans GTM, ouvrez votre conteneur **Server** → *Admin* → *Container settings*. Ajoutez votre domaine de collecte (`https://tag.yoursite.com`) dans le champ **Server container URLs**. GTM sait ainsi où ouvrir le débogueur Preview.
{% endstep %}

{% step %}
**Modifiez le client GA4**

Allez dans **Clients** dans le conteneur serveur. Un client GA4 par défaut s'y trouve déjà : modifiez-le et cochez la case **Migrate from JavaScript Managed Client ID**. Le cookie `FPID` géré par le serveur est ainsi initialisé à partir du cookie GA4 existant au lieu d'en créer un nouveau, et l'historique des visiteurs est préservé pendant la migration.
{% endstep %}

{% step %}
**Créez un tag GA4**

Allez dans **Tags** → **New**, puis sélectionnez **Google Analytics: GA4**.

Paramètres clés :

* **Measurement ID** : laissez vide pour transmettre l'identifiant envoyé par le conteneur web, quel qu'il soit, ou saisissez un identifiant précis pour forcer tous les hits du serveur vers une seule propriété GA4.
* **Cookie management** : choisissez **Server-managed** pour que le serveur écrive le cookie GA4 par `Set-Cookie`.

{% hint style="info" %}
**Pourquoi les cookies gérés par le serveur comptent**

Safari efface le stockage écrit en JavaScript après sept jours de navigation sans visite sur votre site. Un cookie posé par le serveur dans un en-tête `Set-Cookie` n'est pas soumis à cette règle. Il ne s'agit pas d'un plafond sur la date d'expiration : mesuré sous Safari 26, un cookie first-party `_ga` expire toujours au bout d'environ treize mois. Ce qui change, c'est le visiteur qui revient après plus d'une semaine d'absence.
{% endhint %}
{% endstep %}

{% step %}
**Créez le déclencheur**

Ajoutez un déclencheur de type **Custom** avec la règle : `Client Name` **equals** `GA4`. Le tag se déclenche ainsi pour chaque événement GA4 que le serveur reçoit.

Enregistrez le tag, puis cliquez sur **Submit** pour publier le conteneur serveur.
{% endstep %}
{% endstepper %}

***

## Étape 5 : configurer le tag GA4 dans votre conteneur web

C'est cette étape qui fait réellement passer vos hits de mesure par le serveur. Sans elle, le serveur reste inactif : votre conteneur web continue d'envoyer les données directement à Google.

{% stepper %}
{% step %}
**Ouvrez votre conteneur web dans GTM**

Allez dans votre conteneur **Web**, celui qui est actuellement déployé sur votre site.
{% endstep %}

{% step %}
**Modifiez votre tag GA4 Configuration**

Ouvrez votre tag GA4 Configuration (ou vos tags GA4 Event si vous n'utilisez pas de tag de configuration). Repérez le champ **Server container URL** : il peut être masqué sous *Advanced settings* selon votre version de GTM.

Saisissez votre domaine de collecte : `https://tag.yoursite.com`.

Le tag GA4 envoie ainsi ses hits à votre serveur au lieu de les envoyer directement à Google. Chaque événement (pages vues, achats, événements personnalisés) transitera par sGTM avant d'atteindre GA4 et vos autres destinations.

{% hint style="warning" %}
Veillez à utiliser `https://` et à ne pas mettre de barre oblique finale. Avec une URL incorrecte, les hits ne vont nulle part et le serveur ne voit rien.
{% endhint %}
{% endstep %}

{% step %}
**Validez et publiez**

Enregistrez le tag et cliquez sur **Submit** pour publier le conteneur web. À partir de ce moment, les hits passent par votre serveur.
{% endstep %}
{% endstepper %}

***

## Étape 6 : remplacer le snippet sur votre site

De retour dans QUANTI:, allez dans votre serveur → **Web containers** → ajoutez l'identifiant de votre conteneur web (le `GTM-XXXXXXX` de votre conteneur **Web**, pas celui du serveur).

QUANTI: génère un snippet de remplacement. Il ressemble au snippet GTM standard, mais les chemins et l'identifiant du conteneur sont propres à votre serveur : c'est ainsi qu'il échappe aux motifs que ciblent les bloqueurs de publicité.

Remplacez le snippet GTM existant sur chaque page de votre site par celui qui a été généré : le premier bloc se place le plus haut possible dans `<head>`, le second juste après la balise ouvrante `<body>`.

{% hint style="warning" %}
**Ne modifiez pas à la main les URL du snippet.** Les chemins sont liés à votre serveur et à votre conteneur précis. Une variante modifiée à la main renverra un `404`.

Vous pouvez migrer un site à la fois. Les sites qui utilisent encore le snippet d'origine continuent de collecter normalement, et vous pouvez aussi revenir en arrière à tout moment en restaurant le snippet précédent.
{% endhint %}

***

## Étape 7 : vérifier la configuration

Ouvrez **Preview** dans votre conteneur serveur GTM (toujours depuis GTM, jamais en rejouant un ancien lien). Chargez une page de votre site et vérifiez que :

* Les hits apparaissent dans l'aperçu du serveur GTM avec **Client Name: GA4**.
* Le tag GA4 se déclenche sur ces hits.
* La réponse pose un cookie nommé `FPID` sur votre domaine de collecte.

Dans QUANTI:, le statut du serveur doit être **Active** et vous devez voir les **Billable hits** augmenter en quelques minutes.

{% hint style="info" %}
**Billable hits et trafic**

*Traffic* compte chaque requête qui a atteint le serveur, y compris les contrôles de santé. *Billable hits* ne compte que les requêtes `GET` ou `POST` auxquelles votre conteneur a répondu par un `2xx`. Les deux chiffres seront différents : c'est normal. Consultez la [référence des champs](field-reference.md) pour le détail complet.
{% endhint %}

***

## Et ensuite

Une fois le serveur en service et le snippet en place, vous pouvez aller plus loin :

* **Ajoutez des destinations CAPI** : envoyez des événements de conversion server-side directement à Meta, TikTok, Pinterest et d'autres depuis le même conteneur serveur.
* **Déclarez vos autres sites** : un seul serveur peut servir plusieurs conteneurs web, chacun avec son propre snippet. Voir [Un serveur, plusieurs sites](README.md#one-server-several-sites).
* **Ajoutez vos domaines des autres pays** : le même serveur peut répondre sur `tag.yoursite.be`, `tag.yoursite.de`… chacun avec ses propres enregistrements DNS et son propre snippet. Voir [Un serveur, plusieurs domaines](README.md#one-server-several-domains).
