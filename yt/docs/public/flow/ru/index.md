---
title: "{{product-name}} Flow"
---

# {{product-name}} Flow

{{product-name}} Flow — фреймворк для потоковой обработки данных поверх {{product-name}}.

::: page-constructor
blocks:
  - type: content-layout-block
    className: yt-module-home-actions
    size: s
    textWidth: l
    resetPaddings: true
    textContent:
      buttons:
        - text: "Как запустить первый пайплайн"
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
        title: "Разработка пайплайна"
        className: yt-icon-curly-brackets
        gravityIcon: CurlyBrackets
        links:
          - text: "Выбор языка и SDK"
            url: "start.md"
            theme: normal
          - text: "Модель Computation"
            url: "concepts/computation.md"
            theme: normal
          - text: "Спека пайплайна"
            url: "concepts/spec.md"
            theme: normal
          - text: "Примеры задач"
            url: "tasks.md"
            theme: normal
      - type: basic-card
        title: "Источники и приёмники"
        className: yt-icon-database
        gravityIcon: Database
        links:
          - text: "Чтение из очередей"
            url: "connectors/queue.md"
            theme: normal
          - text: "Чтение из статических таблиц"
            url: "connectors/static-table.md"
            theme: normal
          - text: "Запись в сортированные динамические таблицы"
            url: "connectors/sorted-dynamic-table.md"
            theme: normal
          - text: "Экспорт в статические таблицы"
            url: "extensions/static-table-export.md"
            theme: normal
      - type: basic-card
        title: "Состояние и гарантии"
        className: yt-icon-shield-check
        gravityIcon: ShieldCheck
        links:
          - text: "Stateful-обработка"
            url: "concepts/stateful.md"
            theme: normal
          - text: "Выбор таблиц стейта"
            url: "devops/state-tables-choice.md"
            theme: normal
          - text: "Гарантии обработки"
            url: "concepts/guarantees.md"
            theme: normal
          - text: "Порядок обработки сообщений"
            url: "concepts/ordering.md"
            theme: normal
      - type: basic-card
        title: "Развёртывание и обновление"
        className: yt-icon-play
        gravityIcon: Play
        links:
          - text: "Первичный деплой"
            url: "devops/vanilla/initial-deploy.md"
            theme: normal
          - text: "Обновление пайплайна"
            url: "{{ flow-docs-root }}/{{ lang }}/devops/vanilla/releases{{ docs-revision-query }}#update"
            theme: normal
          - text: "Пауза и остановка пайплайна"
            url: "devops/vanilla/pipeline-operations.md"
            theme: normal
          - text: "Команды Flow CLI"
            url: "tools/cli.md"
            theme: normal
      - type: basic-card
        title: "Диагностика"
        className: yt-icon-magnifier
        gravityIcon: Magnifier
        links:
          - text: "Проверка состояния и джобов"
            url: "devops/diagnostics.md"
            theme: normal
          - text: "Логи контроллера и воркеров"
            url: "devops/vanilla/diagnostics/logs.md"
            theme: normal
          - text: "Падения и зависания"
            url: "devops/troubleshooting.md"
            theme: normal
          - text: "Сохранение проблемных сообщений"
            url: "concepts/failed-messages.md"
            theme: normal
      - type: basic-card
        title: "Производительность и ресурсы"
        className: yt-icon-speedometer
        gravityIcon: Speedometer
        links:
          - text: "Медленная обработка"
            url: "{{ flow-docs-root }}/{{ lang }}/devops/troubleshooting{{ docs-revision-query }}#slow-processing"
            theme: normal
          - text: "Профилирование"
            url: "devops/profiling.md"
            theme: normal
          - text: "Автоскейлер"
            url: "concepts/autoscaler.md"
            theme: normal
          - text: "Группы воркеров"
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
        [FAQ](faq.md) · [Справочник конфигураций](generated_docs/all_yson_structs.md)
:::

<!-- BEGIN GENERATED NAVIGATION ASSETS -->
{% include [navigation-assets](../_includes/navigation-assets.md) %}
<!-- END GENERATED NAVIGATION ASSETS -->
