---
description: "Posez vos questions sur vos données marketing en langage naturel depuis Claude, ChatGPT, Copilot ou Le Chat, connectés à votre data warehouse par le serveur MCP QUANTI:."
layout:
  width: wide
  title:
    visible: true
  description:
    visible: true
  tableOfContents:
    visible: true
  outline:
    visible: false
  pagination:
    visible: false
---

# Ask AI : interrogez vos données marketing depuis votre propre assistant IA

<div align="left"><figure><img src="../.gitbook/assets/product-ask-ai.svg" alt="Ask AI" width="48"><figcaption></figcaption></figure></div>

Ask AI connecte votre propre assistant IA (Claude, ChatGPT, Copilot, Le Chat…) à votre data warehouse par le serveur MCP QUANTI:. Les use cases lui donnent des analyses prêtes à l'emploi, et les tableaux de bord transforment ses réponses en rapports partageables.

<figure><picture><source srcset="../.gitbook/assets/ask-ai-overview_dark.svg" media="(prefers-color-scheme: dark)"><img src="../.gitbook/assets/ask-ai-overview.svg" alt="Votre propre assistant IA se connecte au serveur MCP QUANTI:, qui exécute des requêtes en lecture seule sur votre data warehouse et construit des tableaux de bord à jour."></picture><figcaption></figcaption></figure>

{% hint style="info" %}
**QUANTI: ne fournit pas d'assistant IA.** Vous continuez d'utiliser le vôtre, et il interroge directement vos données.
{% endhint %}

## Comment ça marche

{% stepper %}
{% step %}
### Connectez votre assistant

Ajoutez le serveur MCP QUANTI: à votre assistant IA, avec l'URL `https://ai.quanti.io/mcp`. L'accès est accordé par OAuth 2.0, projet par projet.
{% endstep %}

{% step %}
### Posez votre question

Posez-la comme elle vous vient, par exemple : « Quelles sont mes 10 meilleures campagnes Google Ads ce mois-ci en termes de ROAS ? »
{% endstep %}

{% step %}
### Obtenez la réponse

Votre assistant découvre vos tables et vos colonnes, génère la requête SQL, l'exécute en lecture seule sur votre data warehouse, et présente le résultat.
{% endstep %}
{% endstepper %}

<a href="https://docs.quanti.io/ask-ai/mcp-set-up" class="button secondary">Configurer le MCP</a>

## Ce que vous pouvez en faire

<table data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-cover data-type="image">Cover image</th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Interroger vos données en langage naturel</strong></td><td>Votre assistant écrit le SQL, l'exécute sur votre data warehouse et présente le résultat.</td><td><a href="../.gitbook/assets/guide_ask_your_data.svg">guide_ask_your_data.svg</a></td><td><a href="https://docs.quanti.io/ask-ai/mcp-overview">Interroger vos données en langage naturel</a></td></tr><tr><td><strong>Construire un tableau de bord en le décrivant</strong></td><td>Décrivez les indicateurs, la période et la mise en page. Votre assistant construit une page à jour, avec une URL permanente à partager.</td><td><a href="../.gitbook/assets/guide_dashboards.svg">guide_dashboards.svg</a></td><td><a href="https://docs.quanti.io/ask-ai/dashboards/create-dashboard">Construire un tableau de bord en le décrivant</a></td></tr><tr><td><strong>Réutiliser les analyses qui marchent</strong></td><td>Les use cases sont des analyses prêtes à l'emploi, construites sur vos Pre-built Reports. Enregistrez les vôtres et partagez-les avec votre équipe.</td><td><a href="../.gitbook/assets/guide_saved_analyses.svg">guide_saved_analyses.svg</a></td><td><a href="https://docs.quanti.io/ask-ai/use-case">Réutiliser les analyses qui marchent</a></td></tr></tbody></table>

## Documentation

La documentation de référence est pour l'instant en anglais.

<table data-view="cards"><thead><tr><th width="48"></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><i class="fa-lightbulb"></i></td><td><strong>Use cases</strong></td><td>Des analyses prêtes à l'emploi, construites sur vos Pre-built Reports.</td><td><a href="https://docs.quanti.io/ask-ai/use-case">Use cases</a></td></tr><tr><td><i class="fa-diagram-project"></i></td><td><strong>Semantic View</strong></td><td>Exposez au Semantic Layer des tables déjà présentes dans votre projet BigQuery.</td><td><a href="../connectors/custom-connectors/semantic-connector.md">Semantic View</a></td></tr><tr><td><i class="fa-chart-pie"></i></td><td><strong>Tableaux de bord</strong></td><td>Des rapports partageables et toujours à jour, construits avec votre propre assistant IA.</td><td><a href="https://docs.quanti.io/ask-ai/dashboards">Tableaux de bord</a></td></tr><tr><td><i class="fa-circle-nodes"></i></td><td><strong>Présentation du MCP</strong></td><td>Laissez votre assistant IA interroger votre data warehouse.</td><td><a href="https://docs.quanti.io/ask-ai/mcp-overview">Présentation du MCP</a></td></tr><tr><td><i class="fa-gear"></i></td><td><strong>Configurer le MCP</strong></td><td>Connectez QUANTI: à votre assistant IA.</td><td><a href="https://docs.quanti.io/ask-ai/mcp-set-up">Configurer le MCP</a></td></tr></tbody></table>

<a href="https://www.quanti.io/contact" class="button primary">Demander une démo</a>
