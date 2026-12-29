---
title: FLYT
---

# FLYT

Stream and batch data processing in {{product-name}} with Apache Flink.

::: page-constructor
blocks:
  - type: content-layout-block
    className: yt-module-home-actions
    size: s
    textWidth: l
    resetPaddings: true
    textContent:
      buttons:
        - text: "How to run your first Flink pipeline"
          url: "{{ flyt-docs-root }}/{{ lang }}/reference/flink-connector-ytsaurus{{ docs-revision-query }}#quick-start-guide"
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
        title: "Pipeline launch"
        className: yt-icon-play
        gravityIcon: Play
        links:
          - text: "Running the demo job"
            url: "{{ flyt-docs-root }}/{{ lang }}/reference/flink-connector-ytsaurus{{ docs-revision-query }}#quick-start-run-demo-job"
            theme: normal
          - text: "Flink SQL examples"
            url: "{{ flyt-docs-root }}/{{ lang }}/reference/flink-connector-ytsaurus{{ docs-revision-query }}#examples"
            theme: normal
      - type: basic-card
        title: "Connector setup"
        className: yt-icon-gear
        gravityIcon: Gear
        links:
          - text: "Connector installation"
            url: "{{ flyt-docs-root }}/{{ lang }}/reference/flink-connector-ytsaurus{{ docs-revision-query }}#installation"
            theme: normal
          - text: "Configuration options"
            url: "{{ flyt-docs-root }}/{{ lang }}/reference/flink-connector-ytsaurus{{ docs-revision-query }}#configuration-options"
            theme: normal
          - text: "Authentication"
            url: "{{ flyt-docs-root }}/{{ lang }}/reference/flink-connector-ytsaurus{{ docs-revision-query }}#authentication"
            theme: normal
      - type: basic-card
        title: "Tables and YSON"
        className: yt-icon-database
        gravityIcon: Database
        links:
          - text: "Table schema"
            url: "{{ flyt-docs-root }}/{{ lang }}/reference/flink-connector-ytsaurus{{ docs-revision-query }}#schema-definition"
            theme: normal
          - text: "Data partitioning"
            url: "{{ flyt-docs-root }}/{{ lang }}/reference/flink-connector-ytsaurus{{ docs-revision-query }}#data-partitioning"
            theme: normal
          - text: "YSON Formatter"
            url: "reference/flink-yson.md"
            theme: normal
  - type: content-layout-block
    size: s
    textWidth: l
    indent:
      top: s
      bottom: "0"
    textContent:
      text: >-
        [FLYT overview](concepts/index.md) · [Contact support]({{ community-tg }})
:::

<!-- BEGIN GENERATED NAVIGATION ASSETS -->
{% include [navigation-assets](../_includes/navigation-assets.md) %}
<!-- END GENERATED NAVIGATION ASSETS -->
