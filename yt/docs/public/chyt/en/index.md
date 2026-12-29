---
title: CHYT
---

# CHYT

ClickHouse queries on data stored in {{product-name}}.

::: page-constructor
blocks:
  - type: content-layout-block
    className: yt-module-home-actions
    size: s
    textWidth: l
    resetPaddings: true
    textContent:
      buttons:
        - text: "How to run your first query"
          url: "getting-started/try-chyt.md"
          theme: action
          size: l
  - type: card-layout-block
    className: yt-module-home-cards
    indent:
      top: s
      bottom: s
    animated: false
    colSizes:
      all: 12
      sm: 6
      md: 4
    children:
      - type: basic-card
        title: "Querying data"
        className: yt-icon-database
        gravityIcon: Database
        links:
          - text: "Reading and writing tables"
            url: "user-guide/queries/yt-tables.md"
            theme: normal
          - text: "Running queries via CLI and Python API"
            url: "user-guide/queries/cli-and-api.md"
            theme: normal
          - text: "CLI and Python API parameters"
            url: "reference/queries/execute.md"
            theme: normal
          - text: "Query settings"
            url: "reference/queries/query-settings.md"
            theme: normal
      - type: basic-card
        title: "Clique management"
        className: yt-icon-server
        gravityIcon: Server
        links:
          - text: "Creating and starting a clique"
            url: "user-guide/cliques/create-start.md"
            theme: normal
          - text: "Clique access permissions"
            url: "user-guide/cliques/acl.md"
            theme: normal
          - text: "Adding compute resources"
            url: "user-guide/cliques/manage-resources.md"
            theme: normal
          - text: "Clique settings"
            url: "reference/cliques/clique-settings.md"
            theme: normal
      - type: basic-card
        title: "Troubleshooting"
        className: yt-icon-magnifier
        gravityIcon: Magnifier
        links:
          - text: "Query logs"
            url: "user-guide/diagnostics/queries/query-logs.md"
            theme: normal
          - text: "Query performance"
            url: "user-guide/diagnostics/queries/performance.md"
            theme: normal
          - text: "Inspecting failed jobs"
            url: "user-guide/diagnostics/cliques/failed-jobs.md"
            theme: normal
  - type: content-layout-block
    size: s
    textWidth: l
    indent:
      top: s
      bottom: "0"
    textContent:
      text: >-
        [Release notes](release-notes.md) · [FAQ](getting-started/faq-chyt.md)
:::

<!-- BEGIN GENERATED NAVIGATION ASSETS -->
{% include [navigation-assets](../_includes/navigation-assets.md) %}
<!-- END GENERATED NAVIGATION ASSETS -->
