# sGTM : référence des champs

Référence, champ par champ, des serveurs de tagging server-side.

Chaque section ci-dessous est adressée directement par le panneau d'aide du produit : **le titre est la clé**, il doit donc rester stable. Un titre lisible peut suivre après un tiret cadratin : il devient le titre du panneau.

### container_config — Où trouver la configuration de votre conteneur

Le **Container Config** de votre conteneur **serveur** Tag Manager : une longue chaîne encodée qui porte l'identifiant de votre conteneur, son environnement et son code d'autorisation. Ce n'est pas l'identifiant `GTM-XXXXXXX`.

**Où le trouver**

[Vidéo : trouver votre Container Config dans Tag Manager](https://quanti-docs-assets.s3.fr-par.scw.cloud/sgtm/gtm-container-config-20260917.mp4)

Dans [Tag Manager](https://tagmanager.google.com), ouvrez votre conteneur **Server** → *Admin* → *Container Settings* → *Manually provision tagging server* → copiez le bloc **Container Config**.

**Pourquoi c'est important**

Si vous collez l'identifiant du conteneur à la place de la configuration, le serveur n'a pas de code d'autorisation et ne peut pas récupérer votre conteneur auprès de Google : il démarre, puis ne répond rien d'utile. La configuration est la seule valeur qui porte les trois éléments à la fois.

**Est-ce un secret ?**

Oui. Elle encode le code d'autorisation de votre conteneur. Nous la stockons dans un coffre-fort de secrets, jamais dans notre base de données, et elle n'est plus jamais affichée après la configuration.

### subdomain — Le sous-domaine que votre site appellera

La partie hôte de votre domaine de collecte, avant votre propre domaine : `gtm` donne `gtm.yoursite.com`. Toutes les requêtes de tagging de votre site y sont envoyées.

**Choisissez-le avant de commencer :** le changer plus tard oblige à modifier le snippet sur chaque page de chaque site qui l'utilise.

**Pourquoi ce doit être votre propre domaine**

Un serveur de tagging sur un domaine tiers est traité comme tiers par les navigateurs, et ses cookies sont plafonnés ou supprimés. Servir depuis votre propre domaine est toute la raison d'être du produit : c'est ce qui maintient la mesure en vie sous Safari et face aux bloqueurs de publicité.

### dns_zone — Votre domaine, tel que votre registrar le connaît

Le domaine que vous possédez et que vous gérez : `yoursite.com`. Ni le sous-domaine, ni l'hôte complet : seulement la zone dans laquelle vous ajouterez les enregistrements.

Si votre site est `shop.yoursite.com` mais que votre zone DNS est `yoursite.com`, saisissez `yoursite.com` ici. Le champ du sous-domaine, plus haut, contient le reste.

### region — Où tourne votre serveur

L'emplacement physique de la machine qui reçoit votre trafic. Choisissez le plus proche de vos visiteurs : c'est le seul champ, ici, qui influe sur le temps de réponse.

Il ne peut plus être modifié ensuite : déplacer un serveur revient à en créer un nouveau et à refaire pointer le DNS.

### dns_records — Les enregistrements à ajouter chez votre registrar

Ajoutez-les chez votre fournisseur DNS, dans la zone que vous avez déclarée. Nous les vérifions automatiquement et le serveur entre en service une fois qu'ils se sont propagés : généralement quelques minutes, parfois quelques heures.

**Pourquoi A et AAAA, et jamais un CNAME**

Un sous-domaine masqué par un CNAME vers le domaine de quelqu'un d'autre est reconnaissable comme tel (uBlock Origin démasque les CNAME sur Firefox), et il fait dépendre votre mesure d'un nom qui ne vous appartient pas. Des enregistrements qui pointent directement vers des adresses IP gardent toute la chaîne à l'intérieur de votre propre domaine.

Plusieurs fournisseurs ne proposent qu'un CNAME, parce que leur infrastructure ne peut pas garantir une adresse fixe. La nôtre le peut, et c'est voulu.

**TTL**

Utilisez la valeur que nous suggérons. Un TTL plus court ne coûte rien ici et permet à un futur changement de prendre effet rapidement.

### domain_change — Changer le domaine de collecte

Changer ce domaine ne met **pas** à jour le snippet déjà installé sur vos pages. Tant que vous n'avez pas déployé le nouveau, vos sites continuent d'appeler l'ancien hôte, qui cesse de répondre : la collecte s'arrête donc.

Planifiez l'opération dans cet ordre : changez le domaine ici, ajoutez les nouveaux enregistrements DNS, attendez que la vérification passe, puis déployez le nouveau snippet. Pas dans l'ordre inverse.

Les [autres domaines](#extra_domains-collecting-on-several-domains) du serveur ne sont pas concernés : ils continuent de répondre pendant que le domaine principal change.

### extra_domains — Collecter sur plusieurs domaines

Un même serveur peut répondre sur plusieurs domaines : typiquement le même site dans plusieurs pays, par exemple `tag.yoursite.fr`, `tag.yoursite.be` et `tag.yoursite.de`. Chaque domaine a ses propres enregistrements DNS et son propre certificat HTTPS, et tous atteignent le même conteneur de tagging.

**En ajouter un**

Ajoutez le domaine sur la page du serveur, sous *Other domains*, puis ajoutez les deux enregistrements que nous affichons dans la zone DNS de ce domaine. Une fois qu'ils se résolvent, le certificat est émis en quelques minutes et le domaine passe à *Active*. Il ne collecte rien avant cela.

**Chaque site utilise le code de son propre domaine**

Le snippet et le tag QUANTI: sont générés par domaine : choisissez le domaine avant de copier le code. Un site sur `yoursite.be` qui charge depuis `tag.yoursite.fr` continue de fonctionner, mais ses requêtes et ses cookies ne sont plus first-party pour ce site.

**Pas avant qu'il soit actif**

Le code d'un domaine n'est fourni qu'une fois ce domaine actif. Installé plus tôt, il chargerait depuis un nom qui n'a pas encore de certificat, et le site perdrait tous ses tags.

**En retirer un**

Retirer un domaine arrête la collecte pour tous les sites qui l'appellent : remplacez d'abord leur snippet.

**Facturation**

Le domaine principal est inclus avec le serveur. Chaque domaine supplémentaire est facturé séparément, et tous les domaines d'un serveur partagent ses hits inclus.

### web_container — Où trouver l'identifiant de votre conteneur web

L'identifiant que votre site web **charge déjà**, celui du conteneur **web** de votre compte Tag Manager. Ce n'est *pas* l'identifiant du conteneur serveur affiché plus bas sur cette page, même si les deux ressemblent à `GTM-XXXXXXX`.

**Où le trouver**

1. Ouvrez [Tag Manager](https://tagmanager.google.com) et sélectionnez votre compte.
2. Dans la liste des conteneurs, choisissez celui dont le **Type** est *Web*.
3. L'identifiant apparaît en haut à droite de l'espace de travail, à côté du nom du conteneur.

**Pourquoi c'est important**

Le snippet généré ici remplace celui qui se trouve actuellement sur votre site. Si vous collez à la place l'identifiant de votre conteneur **serveur**, le snippet est parfaitement valide, et le serveur de tagging répond `400`. Votre site se retrouve sans aucun tag, sans que rien dans la page ne le montre.

Nous refusons la valeur lorsqu'elle correspond au conteneur serveur de *ce* serveur, mais nous ne pouvons pas détecter un autre mauvais conteneur : seul votre compte Tag Manager sait lequel votre site charge.

**Plusieurs conteneurs ?**

Déclarez chaque conteneur web que vous chargez par ce serveur. Chacun reçoit son propre snippet : l'identifiant du conteneur est brouillé différemment pour chaque conteneur, un snippet ne peut donc pas être réutilisé de l'un à l'autre.

Si le serveur a [plusieurs domaines](#extra_domains-collecting-on-several-domains), choisissez le domaine du site avant de copier son snippet.

### snippet — Installer le snippet sur votre site

Deux blocs : le premier va dans `<head>`, le plus haut possible ; le second va juste après la balise ouvrante `<body>`. Ils remplacent le snippet Google Tag Manager que vous avez aujourd'hui.

**Vous pouvez migrer un site à la fois.** Les chemins standard continuent d'être servis : un site qui utilise encore l'ancien snippet continue donc de collecter normalement. Vous pouvez aussi revenir en arrière à tout moment en restaurant le snippet précédent : rien n'est perdu côté serveur.

**Ne modifiez pas les URL à la main.** Les chemins sont propres à ce serveur et à ce conteneur ; une variante écrite à la main recevra un `404` en réponse.

### adblock_paths — Pourquoi les chemins ont une allure inhabituelle

Les bloqueurs de publicité ne se contentent pas de reconnaître des domaines. Leurs listes de filtrage publiques contiennent des motifs pour les chemins par défaut de Google et pour le paramètre `?id=GTM-…`, y compris sur des domaines first-party. Un serveur de tagging qui garde les chemins par défaut est reconnu quel que soit le domaine sur lequel il tourne.

Ce serveur répond sur des chemins qui n'appartiennent qu'à lui, et masque l'identifiant de votre conteneur dans la chaîne de requête. Le résultat est une requête qu'aucune règle publiée ne reconnaît aujourd'hui.

**Cela ne fonctionne que si votre site utilise le snippet généré.** Servir des chemins inhabituels ne change rien tant que la page demande toujours le chemin standard.

### library_slug — Le chemin sous lequel cette bibliothèque sera servie

Le nom qui apparaît dans l'URL que vos pages appelleront : `tracker` donne `/lib/tracker`. Choisissez quelque chose de neutre : le but est d'éviter le domaine et le nom de fichier du fournisseur, tous deux largement filtrés.

### library_origin — L'URL de l'éditeur à relayer

L'adresse où se trouve le script chez le fournisseur, copiée exactement telle qu'il la publie.

**La barre oblique finale n'est pas cosmétique.** Une origine sans barre finale est un **fichier précis** : `https://cdn.vendor.com/tracker.js` relaie ce fichier et rien d'autre. Une origine avec barre finale est un **répertoire** : tout ce qui se trouve en dessous est accessible. Ajouter une barre oblique à l'adresse d'un fichier fait échouer toutes les requêtes, et le fournisseur répond `404` : le tag cesse donc de fonctionner en silence.

Copiez ce que le fournisseur vous donne, ne le remettez pas en forme.

### billable_hits — Ce qui compte comme un hit facturable

Une requête est facturable lorsque les trois conditions sont réunies :

* c'est un `GET` ou un `POST` ;
* le conteneur de tagging y a répondu avec un statut `2xx` ;
* son chemin n'est pas l'un des points d'entrée techniques (contrôles de santé et assimilés).

**Ce qui n'est jamais facturé :** le script de chargement, les bibliothèques relayées, tout ce à quoi ce serveur répond de lui-même, et toute requête que le conteneur rejette. Si aucun de vos tags ne prend en charge une requête, le conteneur répond `404` et elle n'est pas comptée.

**Un tiret à la place d'un nombre** signifie que ce serveur est antérieur au comptage des hits et n'a pas encore de compteur, et non qu'il n'a reçu aucun trafic. Demandez-nous de le migrer.

### traffic — Requêtes servies

Le nombre de requêtes que ce serveur a traitées sur la période, tel que le mesure le load balancer placé devant lui.

⚠️ **Ce n'est pas le nombre de hits facturables.** Il compte chaque requête qui a atteint le serveur, y compris nos propres contrôles de santé et les requêtes que le conteneur a rejetées, et il ne voit pas le chemin. Utilisez-le pour suivre les tendances et repérer une panne ; utilisez *Billable hits* pour tout ce qui touche à votre facture.

Le taux d'erreur ne compte que les réponses `5xx` : un `4xx` signifie que la requête elle-même était mal formée ou n'a été prise en charge par aucun tag, ce qui renseigne sur l'appelant, pas sur le serveur.

### availability — Comment la disponibilité est mesurée

La part du temps pendant laquelle le serveur a répondu à notre contrôle de santé sur la période. Le contrôle est une vraie requête HTTP adressée au conteneur, pas un simple test de port : un conteneur démarré mais cassé est compté comme indisponible, ce à quoi vous vous attendriez.

**Aucun verdict avant que le serveur soit actif.** Pendant la configuration, l'infrastructure existe avant que les conteneurs aient fini de démarrer ; afficher "not responding" à ce moment-là annoncerait une panne là où il n'y a qu'une attente.

**Historique :** notre fournisseur de métriques conserve 31 jours. Nous archivons chaque jour pour garder une année complète : un chiffre de long terme reste ainsi disponible même après la suppression d'un serveur.

### server_status — Ce que signifie chaque statut

| Statut | Ce qui se passe |
| --- | --- |
| Creating | La machine est en cours de création. |
| Pending DNS | En attente de la résolution de vos enregistrements. Rien à faire de notre côté. |
| Issuing certificate | Le certificat HTTPS est en cours d'émission pour votre domaine. |
| Starting | La machine est démarrée et installe les conteneurs de tagging. |
| Active | Le serveur répond sur votre domaine. |

**Starting peut durer jusqu'à quinze minutes.** Le serveur télécharge l'image du conteneur de Google au premier démarrage ; il n'est pas bloqué. Nous ne déclarons le serveur actif qu'une fois que le point d'entrée de tagging et celui de l'aperçu répondent tous les deux : l'annoncer plus tôt enverrait le mode aperçu sur un serveur qui n'est pas prêt, ce qui ressemble trait pour trait à une configuration cassée.

Au-delà de quinze minutes, nous arrêtons et signalons une erreur plutôt que de laisser un serveur qui a l'air sain alors qu'il ne répond rien.

### ga4_routing — Envoyer vos hits GA4 vers ce serveur

Le snippet ne change que l'endroit d'où Tag Manager est téléchargé. Vos hits GA4 continuent d'aller directement chez Google tant que le tag Google de votre conteneur web ne pointe pas vers ce serveur.

**Où le trouver**

Dans Tag Manager, ouvrez votre conteneur web, puis votre tag Google (son identifiant commence par G-). Dans Configuration settings, ajoutez le paramètre server_container_url avec votre domaine de collecte comme valeur, par exemple https://tag.yoursite.com. Publiez le conteneur web. Les tags Google Ads restés dans le navigateur continuent d'envoyer directement à Google : déplacez-les dans votre conteneur serveur pour les faire passer par ce serveur.

**Pourquoi c'est important**

Écrire l'URL sans https:// ou avec une barre oblique finale : les hits ne vont nulle part et le serveur ne voit rien. Sans le paramètre, le serveur reste inactif et votre site continue d'envoyer ses données directement à Google.

### migration — Quitter un autre hébergeur sans interruption

Répondez Yes lorsque ce sous-domaine sert déjà un serveur de tagging server-side chez un autre hébergeur et qu'il garde son nom. QUANTI: le branche sur votre nouveau serveur, avec un certificat HTTPS valide, avant que vous ne changiez ses enregistrements DNS : aucun visiteur n'est donc coupé, quel que soit votre TTL.

**Où le trouver**

QUANTI: vous donne un enregistrement TXT nommé `_acme-challenge.<your subdomain>` à ajouter dans votre zone DNS, chez votre hébergeur DNS. Une fois que le serveur affiche « Ready to switch », il présente les enregistrements A et AAAA vers lesquels basculer ; vous les changez quand vous le voulez.

**Pourquoi c'est important**

Changer les enregistrements A/AAAA avant « Ready to switch ». Les visiteurs dont le DNS voit déjà le changement atteignent un serveur qui n'a pas encore de certificat pour votre sous-domaine : leur navigateur refuse la connexion et aucun tag ne se déclenche, aussi longtemps que leur DNS garde le changement (jusqu'à votre TTL).

**Vérifier la bascule**

Votre propre ordinateur peut garder l'ancienne adresse bien au-delà du TTL, et afficher l'hébergeur précédent alors que le reste du monde atteint déjà QUANTI:. Vérifiez avec un résolveur public (par exemple `dig @8.8.8.8 <your subdomain>`) avant de conclure que la bascule a échoué.

### inherited_paths — Chemins de chargement conservés de votre hébergeur précédent

Certains hébergeurs chargent GTM depuis un chemin qui leur est propre, par exemple `https://trk.yoursite.com/a1b2c3d4.js?id=GTM-XXXX`. Déclarer ce chemin permet à votre serveur QUANTI: d'y répondre aussi : le snippet de votre site web reste tel quel au moment de la bascule.

**Où le trouver**

Dans le code source des pages de votre site web, le `src` du snippet Tag Manager qui pointe vers votre sous-domaine (le script, et l'iframe noscript). « Detect from my site » le lit pour vous. Jusqu'à 4 chemins.

**Pourquoi c'est important**

Basculer le DNS sans déclarer ce chemin. Le snippet demande à votre nouveau serveur un chemin qu'il ne connaît pas, la requête échoue et le site perd tous ses tags d'un coup. Un chemin dont l'URL ne se termine pas par `?id=` suivi de l'identifiant du conteneur ne peut pas être conservé : le snippet doit être remplacé.

### gtm_connect — Connecter Google Tag Manager

Facultatif. Au lieu de copier la configuration de votre conteneur, choisissez votre conteneur serveur dans votre compte Tag Manager, ou laissez QUANTI: y en créer un nouveau. Vous pouvez aussi sélectionner vos conteneurs web : chacun est déclaré sur votre serveur, et son tag Google est pointé vers votre serveur dans un nouvel espace de travail. QUANTI: ne publie jamais.

**Où le trouver**

Connectez-vous avec un compte Google qui peut modifier les conteneurs de votre compte Tag Manager. Vos modifications attendent dans un espace de travail nommé « Quanti setup » dans chaque conteneur web : relisez-le, puis publiez-le vous-même dans Tag Manager.

**Pourquoi c'est important**

Rien ne change sur votre site tant que vous n'avez pas publié cet espace de travail : vos hits GA4 continuent d'aller directement chez Google. Lorsque vous quittez un autre hébergeur et créez un nouveau conteneur serveur, importez-y un export de votre conteneur actuel avant de basculer votre DNS. Un nouveau conteneur n'a que le client GA4 par défaut : il reçoit vos hits et ne les envoie nulle part.
