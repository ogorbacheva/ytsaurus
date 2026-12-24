---
title: YQL
---

# YQL

A query language for processing data in {{product-name}}.

::: page-constructor
blocks:
  - type: content-layout-block
    size: s
    textWidth: l
    resetPaddings: true
    textContent:
      buttons:
        - text: "How to run your first YQL query"
          url: "{{ yql-docs-root }}/{{ lang }}/yql/{{ docs-revision-query }}#how-to-try"
          theme: action
          size: l
  - type: card-layout-block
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
        title: "Table queries"
        gravityIcon: Database
        links:
          - text: "Reading tables with SELECT"
            url: "yql/syntax/select/index.md"
            theme: normal
          - text: "Writing results with INSERT INTO"
            url: "yql/syntax/insert_into.md"
            theme: normal
          - text: "Joining tables with JOIN"
            url: "yql/syntax/join.md"
            theme: normal
          - text: "Grouping with GROUP BY"
            url: "yql/syntax/group_by.md"
            theme: normal
          - text: "Window functions"
            url: "yql/syntax/window.md"
            theme: normal
      - type: basic-card
        title: "Data transformation"
        gravityIcon: CurlyBrackets
        links:
          - text: "Converting types with CAST"
            url: "yql/types/cast.md"
            theme: normal
          - text: "Replacing NULL with a default value"
            url: "{{ yql-docs-root }}/{{ lang }}/yql/builtins/basic{{ docs-revision-query }}#coalesce"
            theme: normal
          - text: "Pattern matching"
            url: "{{ yql-docs-root }}/{{ lang }}/yql/syntax/expressions{{ docs-revision-query }}#check-match"
            theme: normal
          - text: "Date and time"
            url: "yql/udf/list/datetime.md"
            theme: normal
          - text: "Reading JSON fields"
            url: "yql/recipes/accessing-json.md"
            theme: normal
      - type: basic-card
        title: "Query troubleshooting"
        gravityIcon: Magnifier
        links:
          - text: "Common errors"
            url: "yql/faq/errors.md"
            theme: normal
          - text: "Diagnosing slow queries"
            url: "yql/faq/performance.md"
            theme: normal
          - text: "Query execution stages"
            url: "yql/misc/exec_steps.md"
            theme: normal
  - type: content-layout-block
    size: s
    textWidth: l
    indent:
      top: s
      bottom: "0"
    textContent:
      text: >-
        [FAQ](yql/faq/index.md) · [Release notes](yql/changelog/index.md)
:::

<!-- BEGIN GENERATED NAVIGATION ASSETS -->
{% include [navigation-assets](../_includes/navigation-assets.md) %}
<!-- END GENERATED NAVIGATION ASSETS -->
