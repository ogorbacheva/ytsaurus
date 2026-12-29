---
title: SPYT
---

# SPYT

Apache Spark for processing data in {{product-name}}.

::: page-constructor
blocks:
  - type: content-layout-block
    className: yt-module-home-actions
    size: s
    textWidth: l
    resetPaddings: true
    textContent:
      buttons:
        - text: "How to run your first Spark job"
          url: "getting-started/launch.md"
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
        title: "Spark job submission"
        className: yt-icon-play
        gravityIcon: Play
        links:
          - text: "Choosing how to run Spark jobs"
            url: "{{ spyt-docs-root }}/{{ lang }}/getting-started/overview{{ docs-revision-query }}#submit"
            theme: normal
          - text: "Direct submission with spark-submit"
            url: "{{ spyt-docs-root }}/{{ lang }}/getting-started/launch{{ docs-revision-query }}#submit"
            theme: normal
          - text: "Starting a standalone cluster"
            url: "user-guide/standalone/start.md"
            theme: normal
          - text: "Configuration parameters"
            url: "reference/configuration.md"
            theme: normal
      - type: basic-card
        title: "Development and data"
        className: yt-icon-database
        gravityIcon: Database
        links:
          - text: "Working with data in Spark SQL"
            url: "user-guide/queries/spark-sql.md"
            theme: normal
          - text: "Python applications"
            url: "user-guide/development/python.md"
            theme: normal
          - text: "Working in Jupyter"
            url: "user-guide/development/jupyter.md"
            theme: normal
          - text: "Structured Streaming"
            url: "user-guide/streaming/index.md"
            theme: normal
      - type: basic-card
        title: "Troubleshooting"
        className: yt-icon-magnifier
        gravityIcon: Magnifier
        links:
          - text: "Logs and event logs"
            url: "user-guide/observability/logs.md"
            theme: normal
          - text: "Job history in the History Server"
            url: "user-guide/observability/history-server.md"
            theme: normal
          - text: "Diagnosing direct submission"
            url: "user-guide/diagnostics/direct-submit.md"
            theme: normal
          - text: "Troubleshooting standalone clusters"
            url: "user-guide/diagnostics/standalone-problems.md"
            theme: normal
  - type: content-layout-block
    size: s
    textWidth: l
    indent:
      top: s
      bottom: "0"
    textContent:
      text: >-
        [Release notes]({{ core-docs-root }}/{{ lang }}/reference/releases{{ docs-revision-query }}#spyt-releases)
        · [Version compatibility]({{ spyt-docs-root }}/{{ lang }}/getting-started/overview{{ docs-revision-query }}#spyt-compatibility)
:::

<!-- BEGIN GENERATED NAVIGATION ASSETS -->
{% include [navigation-assets](../_includes/navigation-assets.md) %}
<!-- END GENERATED NAVIGATION ASSETS -->
