---
title: YQL
---

# YQL

Язык запросов для обработки данных в {{product-name}}.

::: page-constructor
blocks:
  - type: content-layout-block
    className: yt-module-home-actions
    size: s
    textWidth: l
    resetPaddings: true
    textContent:
      buttons:
        - text: "Как выполнить первый YQL-запрос"
          url: "{{ yql-docs-root }}/{{ lang }}/yql/{{ docs-revision-query }}#kak-poprobovat"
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
        title: "Запросы к таблицам"
        className: yt-icon-database
        gravityIcon: Database
        links:
          - text: "Чтение таблиц через SELECT"
            url: "yql/syntax/select/index.md"
            theme: normal
          - text: "Запись результатов через INSERT INTO"
            url: "yql/syntax/insert_into.md"
            theme: normal
          - text: "Соединение таблиц через JOIN"
            url: "yql/syntax/join.md"
            theme: normal
          - text: "Группировка через GROUP BY"
            url: "yql/syntax/group_by.md"
            theme: normal
          - text: "Оконные функции"
            url: "yql/syntax/window.md"
            theme: normal
      - type: basic-card
        title: "Преобразование данных"
        className: yt-icon-curly-brackets
        gravityIcon: CurlyBrackets
        links:
          - text: "Преобразование типов через CAST"
            url: "yql/types/cast.md"
            theme: normal
          - text: "Подстановка значения вместо NULL"
            url: "{{ yql-docs-root }}/{{ lang }}/yql/builtins/basic{{ docs-revision-query }}#coalesce"
            theme: normal
          - text: "Поиск по шаблону"
            url: "{{ yql-docs-root }}/{{ lang }}/yql/syntax/expressions{{ docs-revision-query }}#check-match"
            theme: normal
          - text: "Дата и время"
            url: "yql/udf/list/datetime.md"
            theme: normal
          - text: "Чтение полей JSON"
            url: "yql/recipes/accessing-json.md"
            theme: normal
      - type: basic-card
        title: "Диагностика запросов"
        className: yt-icon-magnifier
        gravityIcon: Magnifier
        links:
          - text: "Типовые ошибки"
            url: "yql/faq/errors.md"
            theme: normal
          - text: "Причины медленных запросов"
            url: "yql/faq/performance.md"
            theme: normal
          - text: "Этапы исполнения запроса"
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
        [FAQ](yql/faq/index.md) · [Список изменений](yql/changelog/index.md)
:::

<!-- BEGIN GENERATED NAVIGATION ASSETS -->
{% include [navigation-assets](../_includes/navigation-assets.md) %}
<!-- END GENERATED NAVIGATION ASSETS -->
