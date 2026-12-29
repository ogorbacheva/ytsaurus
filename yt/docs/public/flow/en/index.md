---
title: "{{product-name}} Flow"
---

# {{product-name}} Flow

{{product-name}} Flow is a streaming data processing framework built on {{product-name}}.

::: page-constructor
blocks:
  - type: content-layout-block
    className: yt-module-home-actions
    size: s
    textWidth: l
    resetPaddings: true
    textContent:
      buttons:
        - text: "How to launch your first pipeline"
          url: "quickstart.md"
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
        title: "Pipeline development"
        className: yt-icon-curly-brackets
        gravityIcon: CurlyBrackets
        links:
          - text: "Choosing a language and SDK"
            url: "start.md"
            theme: normal
          - text: "Computation model"
            url: "concepts/computation.md"
            theme: normal
          - text: "Pipeline specification"
            url: "concepts/spec.md"
            theme: normal
          - text: "Example use cases"
            url: "tasks.md"
            theme: normal
      - type: basic-card
        title: "Sources and sinks"
        className: yt-icon-database
        gravityIcon: Database
        links:
          - text: "Reading from queues"
            url: "connectors/queue.md"
            theme: normal
          - text: "Reading from static tables"
            url: "connectors/static-table.md"
            theme: normal
          - text: "Writing to sorted dynamic tables"
            url: "connectors/sorted-dynamic-table.md"
            theme: normal
          - text: "Exporting to static tables"
            url: "extensions/static-table-export.md"
            theme: normal
      - type: basic-card
        title: "State and guarantees"
        className: yt-icon-shield-check
        gravityIcon: ShieldCheck
        links:
          - text: "Stateful processing"
            url: "concepts/stateful.md"
            theme: normal
          - text: "Choosing state tables"
            url: "devops/state-tables-choice.md"
            theme: normal
          - text: "Processing guarantees"
            url: "concepts/guarantees.md"
            theme: normal
          - text: "Message ordering"
            url: "concepts/ordering.md"
            theme: normal
      - type: basic-card
        title: "Deployment and updates"
        className: yt-icon-play
        gravityIcon: Play
        links:
          - text: "Initial deployment"
            url: "devops/vanilla/initial-deploy.md"
            theme: normal
          - text: "Updating a pipeline"
            url: "{{ flow-docs-root }}/{{ lang }}/devops/vanilla/releases{{ docs-revision-query }}#update"
            theme: normal
          - text: "Pausing and stopping a pipeline"
            url: "devops/vanilla/pipeline-operations.md"
            theme: normal
          - text: "Flow CLI commands"
            url: "tools/cli.md"
            theme: normal
      - type: basic-card
        title: "Troubleshooting"
        className: yt-icon-magnifier
        gravityIcon: Magnifier
        links:
          - text: "Checking pipeline and job state"
            url: "devops/diagnostics.md"
            theme: normal
          - text: "Controller and worker logs"
            url: "devops/vanilla/diagnostics/logs.md"
            theme: normal
          - text: "Job failures and stalls"
            url: "devops/troubleshooting.md"
            theme: normal
          - text: "Saving failed messages"
            url: "concepts/failed-messages.md"
            theme: normal
      - type: basic-card
        title: "Performance and resources"
        className: yt-icon-speedometer
        gravityIcon: Speedometer
        links:
          - text: "Slow processing"
            url: "{{ flow-docs-root }}/{{ lang }}/devops/troubleshooting{{ docs-revision-query }}#slow-processing"
            theme: normal
          - text: "Profiling"
            url: "devops/profiling.md"
            theme: normal
          - text: "Autoscaler"
            url: "concepts/autoscaler.md"
            theme: normal
          - text: "Worker groups"
            url: "concepts/worker_groups.md"
            theme: normal
  - type: content-layout-block
    size: s
    textWidth: l
    indent:
      top: s
      bottom: "0"
    textContent:
      text: >-
        [FAQ](faq.md) · [Configuration reference](generated_docs/all_yson_structs.md)
:::

<!-- BEGIN GENERATED NAVIGATION ASSETS -->
{% include [navigation-assets](../_includes/navigation-assets.md) %}
<!-- END GENERATED NAVIGATION ASSETS -->
