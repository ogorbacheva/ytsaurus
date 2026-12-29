---
title: CHYT
---

# CHYT

ClickHouse-запросы к данным в {{product-name}}.

::: page-constructor
blocks:
  - type: content-layout-block
    className: yt-module-home-actions
    size: s
    textWidth: l
    resetPaddings: true
    textContent:
      buttons:
        - text: "Как выполнить первый запрос"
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
        title: "Запросы к данным"
        className: yt-icon-database
        gravityIcon: Database
        links:
          - text: "Чтение и запись таблиц"
            url: "user-guide/queries/yt-tables.md"
            theme: normal
          - text: "Запуск через CLI и Python API"
            url: "user-guide/queries/cli-and-api.md"
            theme: normal
          - text: "Параметры CLI и Python API"
            url: "reference/queries/execute.md"
            theme: normal
          - text: "Настройки запросов"
            url: "reference/queries/query-settings.md"
            theme: normal
      - type: basic-card
        title: "Своя клика"
        className: yt-icon-server
        gravityIcon: Server
        links:
          - text: "Создание и запуск клики"
            url: "user-guide/cliques/create-start.md"
            theme: normal
          - text: "Права доступа к клике"
            url: "user-guide/cliques/acl.md"
            theme: normal
          - text: "Добавление ресурсов"
            url: "user-guide/cliques/manage-resources.md"
            theme: normal
          - text: "Настройки клики"
            url: "reference/cliques/clique-settings.md"
            theme: normal
      - type: basic-card
        title: "Диагностика"
        className: yt-icon-magnifier
        gravityIcon: Magnifier
        links:
          - text: "Логи запросов"
            url: "user-guide/diagnostics/queries/query-logs.md"
            theme: normal
          - text: "Производительность запросов"
            url: "user-guide/diagnostics/queries/performance.md"
            theme: normal
          - text: "Проверка упавших джобов"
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
        [История изменений](release-notes.md) · [FAQ](getting-started/faq-chyt.md)
:::

<!-- BEGIN GENERATED NAVIGATION ASSETS -->
{% include [navigation-assets](../_includes/navigation-assets.md) %}
<!-- END GENERATED NAVIGATION ASSETS -->
