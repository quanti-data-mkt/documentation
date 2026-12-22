---
description: "Cette page explique comment configurer le MCP QUANTI: dans votre LLM préféré"
---

# Configurer le MCP

***

{% hint style="info" %}
**URL du serveur MCP QUANTI:**

Utilisez l'URL suivante pour configurer n'importe quel assistant IA :

```
https://ai.quanti.io/mcp
```
{% endhint %}

***

### Configuration par assistant IA

{% stepper %}
{% step %}
#### Claude (Anthropic)

**Claude.ai, Team / Enterprise (organisation)**

> ⚠️ Seuls les **Owners** de l'organisation peuvent ajouter un connecteur personnalisé. Une fois le connecteur ajouté, chaque membre peut l'activer individuellement.

* Connectez-vous à [claude.ai](https://claude.ai)
* Allez dans **Organisation Settings > Connectors**
* Cliquez sur **Add custom connector**
* Saisissez un nom et l'URL du serveur MCP QUANTI:
* Cliquez sur **Add** pour confirmer
* Les membres peuvent ensuite aller dans **Settings > Connectors**, trouver le connecteur dans la liste et cliquer sur **Connect** pour s'authentifier avec leur compte QUANTI:

**Claude.ai, Free / Pro / Max (compte personnel)**

* Connectez-vous à [claude.ai](https://claude.ai)
* Allez dans **Settings > Connectors**
* Cliquez sur **Add custom connector**
* Saisissez un nom et l'URL du serveur MCP QUANTI:
* Cliquez sur **Add** pour confirmer
* Authentifiez-vous avec votre compte QUANTI:

> ℹ️ Les comptes Free sont limités à **un seul connecteur personnalisé**.

**Claude Desktop (application)**

Modifiez le fichier de configuration de Claude :

* **macOS :** `~/Library/Application Support/Claude/claude_desktop_config.json`
* **Windows :** `%APPDATA%\Claude\claude_desktop_config.json`

Ajoutez la configuration suivante :

```json
{
  "mcpServers": {
    "quanti": {
      "url": "https://ai.quanti.io/mcp"
    }
  }
}
```

Redémarrez Claude Desktop. L'icône MCP apparaît dans la zone de saisie.
{% endstep %}

{% step %}
#### ChatGPT (OpenAI)

* Connectez-vous à [chatgpt.com](https://chatgpt.com)
* Allez dans **Settings > Apps**
* Recherchez **QUANTI:** dans le catalogue d'applications
* Cliquez sur **Connect** et authentifiez-vous avec votre compte QUANTI: par OAuth
{% endstep %}

{% step %}
#### Microsoft Copilot

* Ouvrez [copilot.microsoft.com](https://copilot.microsoft.com)
* Allez dans **Settings > Plugins > Add plugin**
* Saisissez l'URL du serveur MCP QUANTI:
* Connectez votre compte QUANTI: par OAuth
{% endstep %}

{% step %}
#### Le Chat (Mistral)

* Connectez-vous à [chat.mistral.ai](https://chat.mistral.ai)
* Allez dans **Settings > Connectors > Add connector**
* Ajoutez l'URL du serveur QUANTI:
* Validez l'authentification OAuth
{% endstep %}
{% endstepper %}

***

### Dépannage

<details>

<summary>Besoin d'aide ?</summary>

Contactez le support QUANTI: à l'adresse [support@quanti.io](mailto:support@quanti.io) ou consultez notre documentation complète sur [www.quanti.io/learn/fr](https://www.quanti.io/learn/fr)

</details>
