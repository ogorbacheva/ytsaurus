---
title: FLYT
---

# FLYT

Потоковая и пакетная обработка данных в {{product-name}} с Apache Flink.

::: page-constructor
blocks:
  - type: content-layout-block
    className: yt-module-home-actions
    size: s
    textWidth: l
    resetPaddings: true
    textContent:
      buttons:
        - text: "Как запустить первый Flink-пайплайн"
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
        title: "Запуск пайплайна"
        className: yt-icon-play
        gravityIcon: Play
        links:
          - text: "Запуск демо-джобы"
            url: "{{ flyt-docs-root }}/{{ lang }}/reference/flink-connector-ytsaurus{{ docs-revision-query }}#quick-start-run-demo-job"
            theme: normal
          - text: "Примеры Flink SQL"
            url: "{{ flyt-docs-root }}/{{ lang }}/reference/flink-connector-ytsaurus{{ docs-revision-query }}#examples"
            theme: normal
      - type: basic-card
        title: "Настройка коннектора"
        className: yt-icon-gear
        gravityIcon: Gear
        links:
          - text: "Установка коннектора"
            url: "{{ flyt-docs-root }}/{{ lang }}/reference/flink-connector-ytsaurus{{ docs-revision-query }}#installation"
            theme: normal
          - text: "Параметры конфигурации"
            url: "{{ flyt-docs-root }}/{{ lang }}/reference/flink-connector-ytsaurus{{ docs-revision-query }}#configuration-options"
            theme: normal
          - text: "Аутентификация"
            url: "{{ flyt-docs-root }}/{{ lang }}/reference/flink-connector-ytsaurus{{ docs-revision-query }}#authentication"
            theme: normal
      - type: basic-card
        title: "Таблицы и YSON"
        className: yt-icon-database
        gravityIcon: Database
        links:
          - text: "Схема таблицы"
            url: "{{ flyt-docs-root }}/{{ lang }}/reference/flink-connector-ytsaurus{{ docs-revision-query }}#schema-definition"
            theme: normal
          - text: "Партиционирование данных"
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
        [Обзор FLYT](concepts/index.md) · [Обратиться в поддержку]({{ community-tg }})
:::

<!-- BEGIN GENERATED NAVIGATION ASSETS -->
{% include [navigation-assets](../_includes/navigation-assets.md) %}
<!-- END GENERATED NAVIGATION ASSETS -->
