---
title: "{{product-name}} Core"
---

# {{product-name}} Core

Хранение данных, распределённые вычисления и управление кластером.

::: page-constructor
blocks:
  - type: content-layout-block
    className: yt-module-home-actions
    size: s
    textWidth: l
    resetPaddings: true
    textContent:
      buttons:
        - text: "Попробовать {{product-name}}"
          url: "tutorials/quick-start.md"
          theme: action
          size: l
        - text: "Установить CLI"
          url: "how-to-guides/api/cli/install.md"
          theme: outlined
          size: l
        - text: "Начать с Python"
          url: "how-to-guides/api/python/start.md"
          theme: outlined
          size: l
  - type: card-layout-block
    className: yt-module-home-cards
    title: "Работа с платформой"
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
        title: "Хранение и Кипарис"
        className: yt-icon-database
        gravityIcon: Database
        links:
          - text: "Как устроен Кипарис"
            url: "concepts/storage/cypress.md"
            theme: normal
          - text: "Работа с файлами и таблицами"
            url: "how-to-guides/storage/examples.md"
            theme: normal
          - text: "Схема таблицы"
            url: "reference/storage/static-schema.md"
            theme: normal
          - text: "Форматы данных"
            url: "reference/storage/formats.md"
            theme: normal
      - type: basic-card
        title: "Динамические таблицы и очереди"
        className: yt-icon-rectangles4
        gravityIcon: Rectangles4
        links:
          - text: "Виды таблиц"
            url: "concepts/dynamic-tables/overview.md"
            theme: normal
          - text: "Монтирование таблицы"
            url: "reference/dynamic-tables/operations.md"
            theme: normal
          - text: "Создание резервной копии"
            url: "tutorials/dynamic-tables/backup-table.md"
            theme: normal
          - text: "Таблица как очередь"
            url: "how-to-guides/dynamic-tables/dynamic-table-queue.md"
            theme: normal
          - text: "Queue API"
            url: "reference/dynamic-tables/queues.md"
            theme: normal
          - text: "Запросы select-rows"
            url: "reference/dynamic-tables/dyn-query-language.md"
            theme: normal
      - type: basic-card
        title: "Операции и джобы"
        className: yt-icon-play
        gravityIcon: Play
        links:
          - text: "Как выполняются операции"
            url: "concepts/data-processing/overview.md"
            theme: normal
          - text: "Пример запуска MapReduce"
            url: "{{ core-docs-root }}/{{ lang }}/tutorials/quick-start{{ docs-revision-query }}#mr"
            theme: normal
          - text: "Настройки операций"
            url: "reference/data-processing/operations/operations-options.md"
            theme: normal
          - text: "Диагностика медленных джобов"
            url: "how-to-guides/problems/jobshell-and-slowjobs.md"
            theme: normal
          - text: "Статистика джобов"
            url: "reference/operations/jobstatistics.md"
            theme: normal
      - type: basic-card
        title: "Ресурсы и квоты"
        className: yt-icon-speedometer
        gravityIcon: Speedometer
        links:
          - text: "Аккаунты и хранение"
            url: "reference/storage/accounts.md"
            theme: normal
          - text: "Квоты на ресурсы"
            url: "reference/quotas/quotas.md"
            theme: normal
          - text: "Управление пулами"
            url: "how-to-guides/resources/manage-pools.md"
            theme: normal
          - text: "Лимиты операций"
            url: "reference/quotas/operations-limits.md"
            theme: normal
      - type: basic-card
        title: "API и интеграции"
        className: yt-icon-terminal
        gravityIcon: Terminal
        links:
          - text: "Выбор между HTTP и RPC"
            url: "concepts/proxy/about.md"
            theme: normal
          - text: "Команды CLI"
            url: "reference/api/cli/commands.md"
            theme: normal
          - text: "Примеры на Python"
            url: "how-to-guides/api/python/examples.md"
            theme: normal
          - text: "Импорт из Hive, S3 и MongoDB ↗ SPYT"
            url: "{{ spyt-docs-root }}/{{ lang }}/user-guide/integrations/import-data{{ docs-revision-query }}"
            theme: normal
      - type: basic-card
        title: "Администратору"
        className: yt-icon-gear
        gravityIcon: Gear
        links:
          - text: "Компоненты кластера"
            url: "reference/components.md"
            theme: normal
          - text: "Совместимость компонентов"
            url: "reference/compatibility.md"
            theme: normal
          - text: "Установка кластера"
            url: "how-to-guides/install-ytsaurus.md"
            theme: normal
          - text: "Мониторинг"
            url: "how-to-guides/cluster/monitoring/monitoring.md"
            theme: normal
          - text: "Эксплуатация"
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
        [Список изменений](reference/releases.md) · [FAQ](reference/faq.md)
:::

<!-- BEGIN GENERATED NAVIGATION ASSETS -->
{% include [navigation-assets](../_includes/navigation-assets.md) %}
<!-- END GENERATED NAVIGATION ASSETS -->
