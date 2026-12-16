---
description: 'Connectez Tiktok à QUANTI: en suivant notre guide de configuration.'
---

# Tiktok

<a href="https://dbdiagram.io/e/683722b0c07db17e778d3253/683722bdc07db17e778d3643" class="button primary" data-icon="table-tree">Pre-built reports et définitions  </a>

***

## <mark style="background-color:blue;">Prérequis</mark>

Pour connecter Tiktok à QUANTI:, vous devez avoir accès à un compte [Tiktok](https://ads.tiktok.com/).

***

## <mark style="background-color:blue;">Instructions de configuration</mark>

1. Connectez votre compte Tiktok pour autoriser QUANTI: à accéder à vos données
2. Connector information
   1. Connector Name : nommez votre connecteur. Ce nom doit être unique.
   2. Dataset ID : définissez l'identifiant du dataset. Il ne doit pas encore exister, car il sera créé et les données y seront envoyées.
3. Sélectionnez les comptes à synchroniser.
4. Select queries : vous pouvez sélectionner les requêtes prédéfinies que vous souhaitez synchroniser.

***

## <mark style="background-color:blue;">Pre-built reports</mark>

### Tables de dimensions (append-only)

* **Advertiser :** attributs au niveau de l'annonceur
* **Campaign history :** attributs au niveau de la campagne
* **Ad group history :** attributs au niveau du groupe d'annonces.
* **Ad history :** attributs au niveau de l'annonce.
* **Image history :** attributs au niveau de l'image (format, dimensions, URL, possibilité d'utilisation en carrousel).
* **Video history :** métadonnées des créations vidéo : format, dimensions (largeur/hauteur), URL de l'image d'aperçu ou de la miniature. Se joint à `ad_history` via `video_id`.

### Tables de métriques (delete-insert sur `_quanti_date`)

* **Ad daily report :** rapport publicitaire au niveau de l'annonce.

***

<a href="https://dbdiagram.io/e/683722b0c07db17e778d3253/683722bdc07db17e778d3643" class="button primary" data-icon="table-tree">Pre-built reports et définitions  </a>
