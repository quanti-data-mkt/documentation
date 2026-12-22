# Tagging server-side

Un serveur de tagging à vous, sur votre propre domaine.

Votre site envoie ses hits de mesure à `tag.yoursite.com` au lieu des domaines de Google. Ce serveur fait tourner le conteneur **serveur** officiel de Google Tag Manager et transmet les données à GA4 et à vos autres destinations.

**Votre conteneur reste le vôtre.** Nous hébergeons et opérons le serveur ; le compte Tag Manager, les tags et les décisions restent entre vos mains. Supprimez le serveur, et votre conteneur reste intact.

## Ce que cela change

**La mesure passe en first-party.** Les requêtes partent vers un sous-domaine de votre propre domaine, via des enregistrements DNS que vous contrôlez.

**Moins de requêtes sont bloquées.** Les chemins et l'identifiant du conteneur sont propres à votre serveur : les listes de filtrage publiées ne les reconnaissent pas.

**Les cookies peuvent être écrits par le serveur.** Un cookie posé par le serveur dans un en-tête `Set-Cookie` n'est pas soumis au plafond que Safari applique au stockage écrit en JavaScript, et qui l'efface après sept jours de navigation sans visite sur votre site. Réglez la gestion des cookies de votre tag GA4 sur *server-managed* pour en bénéficier.

**Vos pages s'allègent.** Les scripts des fournisseurs que vous faites passer par le serveur sont servis depuis votre domaine, et vous pouvez en relayer plusieurs.

**Vous voyez ce qui sort.** Tout passe par votre conteneur : vous décidez de ce que chaque destination reçoit réellement.

## Ce que nous promettons, et ce que nous ne promettons pas

✅ Des chemins et un identifiant de conteneur **propres à votre serveur**, que les listes de filtrage publiques ne reconnaissent pas.

❌ **Pas une immunité contre les bloqueurs.** Une part des requêtes reste blocable sur ses seuls paramètres, que nous ne modifions volontairement pas : les changer casserait les requêtes que vos tags envoient à Google. Quiconque promet l'immunité vous prépare une mauvaise surprise la première fois que vous comparerez les chiffres.

C'est mesuré, pas supposé : nous vérifions nos chemins sur les vraies listes de filtrage (EasyPrivacy, EasyList et les filtres de confidentialité d'uBlock), soit plus de cent mille règles au total.

Une conséquence à connaître : un fournisseur qui donne à tous ses clients le *même* motif voit ce motif finir dans les listes, et il cesse alors de fonctionner pour tout son parc le même jour. Les vôtres sont dérivés pour votre seul serveur.

## Mettre un serveur en place

Quatre étapes, dans cet ordre. Le [guide de configuration](setup-guide.md) détaille chacune d'elles, y compris la configuration de Tag Manager.

1. **La configuration de votre conteneur.** Copiez-la depuis votre conteneur *serveur* Tag Manager. Ce n'est pas l'identifiant du conteneur, qui est une autre valeur.
2. **Votre domaine de collecte.** Choisissez le sous-domaine que votre site appellera, par exemple `tag.yoursite.com`. Choisissez-le avec soin : le changer plus tard oblige à modifier le snippet sur chaque page.
3. **Deux enregistrements DNS.** Ajoutez-les chez votre registrar. Nous les vérifions automatiquement et le serveur est mis en service une fois qu'ils se sont propagés, en général en quelques minutes.
4. **Le snippet.** Remplacez le snippet Google Tag Manager de vos pages par celui que nous générons.

Vous pouvez migrer un site à la fois. Les chemins standards restent servis : un site qui utilise encore l'ancien snippet continue de collecter normalement, et vous pouvez revenir en arrière à tout moment.

## Aperçu et débogage

Le bouton *Preview* de Tag Manager fonctionne comme d'habitude, sur le conteneur serveur comme sur le conteneur web.

Ouvrez-le toujours **depuis Tag Manager**. Un lien d'aperçu porte un identifiant de session de débogage, régénéré à chaque ouverture de l'aperçu ; rejouer un ancien lien envoie vos hits vers une session que personne ne regarde, ce qui ressemble exactement à un serveur qui ne répond pas.

## Un serveur, plusieurs sites

Un même serveur peut servir plusieurs conteneurs web. Déclarez chacun d'eux, et chacun reçoit son propre snippet : l'identifiant du conteneur est brouillé différemment pour chacun, si bien qu'un snippet ne peut pas être réutilisé d'un site à l'autre.

## Un serveur, plusieurs domaines

Un serveur peut aussi répondre sur plusieurs domaines, typiquement le même site dans plusieurs pays : `tag.yoursite.fr`, `tag.yoursite.be`, `tag.yoursite.de`. Chaque domaine a ses propres enregistrements DNS et son propre certificat, et chaque site charge son snippet depuis son propre domaine : sa mesure reste donc first-party.

Le domaine principal est inclus avec le serveur ; chaque domaine supplémentaire est facturé séparément. Tous les domaines d'un serveur partagent ses hits inclus. Détails dans la [référence des champs](field-reference.md#extra_domains-collecting-on-several-domains).

## Ce qui est mesuré

Deux chiffres différents, qui ne veulent pas dire la même chose.

**Hits facturables** : les requêtes que vos tags ont effectivement prises en charge, c'est-à-dire un `GET` ou un `POST` auquel votre conteneur a répondu avec succès. Le script de chargement, les bibliothèques relayées et tout ce à quoi le serveur répond de lui-même ne sont jamais comptés.

**Trafic** : toutes les requêtes qui ont atteint le serveur, contrôles de santé compris. Servez-vous-en pour suivre les tendances et repérer une panne, jamais pour vérifier une facture.

La disponibilité est mesurée avec une vraie requête au conteneur, pas avec un simple test de port : un serveur démarré mais défaillant compte comme indisponible. Nous conservons une année complète d'historique quotidien : le chiffre survit donc au serveur lui-même.

## Champ par champ

Chaque champ des écrans de configuration (la configuration du conteneur, le sous-domaine, les enregistrements DNS, le snippet, les bibliothèques relayées, et ce qui compte exactement comme un hit facturable) est décrit un par un dans la [référence des champs](field-reference.md).

Cette page est aussi celle qu'ouvrent les boutons **?** dans le produit : l'explication que vous lisez à côté d'un champ et celle publiée ici sont le même texte, elles ne peuvent donc jamais diverger.

