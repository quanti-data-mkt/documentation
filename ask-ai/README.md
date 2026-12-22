---
description: 'Ask questions about your marketing data in plain language from Claude, ChatGPT, Copilot or Le Chat, connected to your data warehouse through the QUANTI: MCP server.'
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

# Ask AI: query your marketing data from your own AI assistant

<div align="left"><figure><img src="../.gitbook/assets/product-ask-ai.svg" alt="Ask AI" width="48"><figcaption></figcaption></figure></div>

Ask AI connects your own AI assistant (Claude, ChatGPT, Copilot, Le Chat…) to your warehouse through the QUANTI: MCP server. Use cases give it ready-to-use analyses, and dashboards turn its answers into shareable reports.

<figure><picture><source srcset="../.gitbook/assets/ask-ai-overview_dark.svg" media="(prefers-color-scheme: dark)"><img src="../.gitbook/assets/ask-ai-overview.svg" alt="Your own AI assistant connects to the QUANTI: MCP server, which runs read-only queries on your data warehouse and builds live dashboards."></picture><figcaption></figcaption></figure>

{% hint style="info" %}
**QUANTI: does not provide an AI assistant.** You keep using yours, and it queries your data directly.
{% endhint %}

## How it works

{% stepper %}
{% step %}
### Connect your assistant

Add the QUANTI: MCP server to your AI assistant, with the URL `https://ai.quanti.io/mcp`. Access is granted through OAuth 2.0, project by project.
{% endstep %}

{% step %}
### Ask your question

Ask as you think it, for example: "What are my top 10 Google Ads campaigns this month in terms of ROAS?"
{% endstep %}

{% step %}
### Get the answer

Your assistant discovers your tables and columns, generates the SQL query, runs it read-only on your data warehouse, and presents the result.
{% endstep %}
{% endstepper %}

<a href="../mcp-server/mcp-set-up.md" class="button secondary">MCP Set-up</a>

## What you can do with it

<table data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-cover data-type="image">Cover image</th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Ask your data in plain language</strong></td><td>Your assistant writes the SQL, runs it on your data warehouse and presents the result.</td><td><a href="../.gitbook/assets/guide_ask_your_data.svg">guide_ask_your_data.svg</a></td><td><a href="../mcp-server/mcp-overview.md">MCP overview</a></td></tr><tr><td><strong>Build a dashboard by describing it</strong></td><td>Describe the metrics, the time range and the layout. Your assistant builds a live page with a persistent URL you can share.</td><td><a href="../.gitbook/assets/guide_dashboards.svg">guide_dashboards.svg</a></td><td><a href="../dashboards/create-dashboard.md">Create & share a dashboard</a></td></tr><tr><td><strong>Reuse the analyses that work</strong></td><td>Use cases are ready-to-use analyses built on your pre-built reports. Save your own and share them with your team.</td><td><a href="../.gitbook/assets/guide_saved_analyses.svg">guide_saved_analyses.svg</a></td><td><a href="../concepts/use-case.md">Use cases</a></td></tr></tbody></table>

## Documentation

<table data-view="cards"><thead><tr><th width="48"></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><i class="fa-lightbulb"></i></td><td><strong>Use cases</strong></td><td>Ready-to-use analyses built on your pre-built reports.</td><td><a href="../concepts/use-case.md">Use cases</a></td></tr><tr><td><i class="fa-diagram-project"></i></td><td><strong>Semantic View</strong></td><td>Expose tables already in your BigQuery project to the Semantic Layer.</td><td><a href="../connectors/custom-connectors/semantic-connector.md">Semantic View</a></td></tr><tr><td><i class="fa-chart-pie"></i></td><td><strong>Dashboards</strong></td><td>Shareable, always up-to-date reports, built with your own AI assistant.</td><td><a href="../dashboards/README.md">Dashboards</a></td></tr><tr><td><i class="fa-circle-nodes"></i></td><td><strong>MCP overview</strong></td><td>Let your AI assistant query your warehouse.</td><td><a href="../mcp-server/mcp-overview.md">MCP overview</a></td></tr><tr><td><i class="fa-gear"></i></td><td><strong>MCP Set-up</strong></td><td>Connect QUANTI: to your AI assistant.</td><td><a href="../mcp-server/mcp-set-up.md">MCP Set-up</a></td></tr></tbody></table>

<a href="https://www.quanti.io/contact" class="button primary">Book a demo</a>
