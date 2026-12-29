---
title: "{{product-name}} Core"
---

# {{product-name}} Core

Data storage, distributed computing, and cluster management.

::: page-constructor
blocks:
  - type: content-layout-block
    className: yt-module-home-actions
    size: s
    textWidth: l
    resetPaddings: true
    textContent:
      buttons:
        - text: "Try {{product-name}}"
          url: "tutorials/quick-start.md"
          theme: action
          size: l
        - text: "Install the CLI"
          url: "how-to-guides/api/cli/install.md"
          theme: outlined
          size: l
        - text: "Get started with Python"
          url: "how-to-guides/api/python/start.md"
          theme: outlined
          size: l
  - type: card-layout-block
    className: yt-module-home-cards
    title: "Working with the platform"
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
        title: "Storage and Cypress"
        className: yt-icon-database
        gravityIcon: Database
        links:
          - text: "How Cypress works"
            url: "concepts/storage/cypress.md"
            theme: normal
          - text: "Working with files and tables"
            url: "how-to-guides/storage/examples.md"
            theme: normal
          - text: "Table schemas"
            url: "reference/storage/static-schema.md"
            theme: normal
          - text: "Data formats"
            url: "reference/storage/formats.md"
            theme: normal
      - type: basic-card
        title: "Dynamic tables and queues"
        className: yt-icon-rectangles4
        gravityIcon: Rectangles4
        links:
          - text: "Table types"
            url: "concepts/dynamic-tables/overview.md"
            theme: normal
          - text: "Mount a table"
            url: "reference/dynamic-tables/operations.md"
            theme: normal
          - text: "Back up a table"
            url: "tutorials/dynamic-tables/backup-table.md"
            theme: normal
          - text: "Use a table as a queue"
            url: "how-to-guides/dynamic-tables/dynamic-table-queue.md"
            theme: normal
          - text: "Queue API"
            url: "reference/dynamic-tables/queues.md"
            theme: normal
          - text: "Queries with select-rows"
            url: "reference/dynamic-tables/dyn-query-language.md"
            theme: normal
      - type: basic-card
        title: "Operations and jobs"
        className: yt-icon-play
        gravityIcon: Play
        links:
          - text: "How operations run"
            url: "concepts/data-processing/overview.md"
            theme: normal
          - text: "Run a MapReduce example"
            url: "{{ core-docs-root }}/{{ lang }}/tutorials/quick-start{{ docs-revision-query }}#mr"
            theme: normal
          - text: "Operation settings"
            url: "reference/data-processing/operations/operations-options.md"
            theme: normal
          - text: "Troubleshoot slow jobs"
            url: "how-to-guides/problems/jobshell-and-slowjobs.md"
            theme: normal
          - text: "Job statistics"
            url: "reference/operations/jobstatistics.md"
            theme: normal
      - type: basic-card
        title: "Resources and quotas"
        className: yt-icon-speedometer
        gravityIcon: Speedometer
        links:
          - text: "Accounts and storage"
            url: "reference/storage/accounts.md"
            theme: normal
          - text: "Resource quotas"
            url: "reference/quotas/quotas.md"
            theme: normal
          - text: "Manage pools"
            url: "how-to-guides/resources/manage-pools.md"
            theme: normal
          - text: "Operation limits"
            url: "reference/quotas/operations-limits.md"
            theme: normal
      - type: basic-card
        title: "APIs and integrations"
        className: yt-icon-terminal
        gravityIcon: Terminal
        links:
          - text: "Choosing between HTTP and RPC"
            url: "concepts/proxy/about.md"
            theme: normal
          - text: "CLI commands"
            url: "reference/api/cli/commands.md"
            theme: normal
          - text: "Python examples"
            url: "how-to-guides/api/python/examples.md"
            theme: normal
          - text: "Import from Hive, S3, and MongoDB ↗ SPYT"
            url: "{{ spyt-docs-root }}/{{ lang }}/user-guide/integrations/import-data{{ docs-revision-query }}"
            theme: normal
      - type: basic-card
        title: "For administrators"
        className: yt-icon-gear
        gravityIcon: Gear
        links:
          - text: "Cluster components"
            url: "reference/components.md"
            theme: normal
          - text: "Component compatibility"
            url: "reference/compatibility.md"
            theme: normal
          - text: "Install a cluster"
            url: "how-to-guides/install-ytsaurus.md"
            theme: normal
          - text: "Monitoring"
            url: "how-to-guides/cluster/monitoring/monitoring.md"
            theme: normal
          - text: "Cluster operations"
            url: "how-to-guides/cluster-operations.md"
            theme: normal
  - type: content-layout-block
    size: s
    textWidth: l
    indent:
      top: s
      bottom: "0"
    textContent:
      text: >-
        [Release notes](reference/releases.md) · [FAQ](reference/faq.md)
:::

<!-- BEGIN GENERATED NAVIGATION ASSETS -->
{% include [navigation-assets](../_includes/navigation-assets.md) %}
<!-- END GENERATED NAVIGATION ASSETS -->
