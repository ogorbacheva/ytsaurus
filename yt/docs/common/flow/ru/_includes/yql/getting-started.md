# Быстрый старт в {{product-name}} Flow (YQL)

YQL over Flow позволяет описать [пайплайн](../../../concepts/glossary.md#pipeline) потоковой обработки данных в виде декларативного SQL-запроса — без написания кода на [C++](../../../cpp/getting-started.md), [Java](../../../java/getting-started.md), [Go](../../../go/getting-started.md) или [Python](../../../python/getting-started.md). Пайплайн запускается как ванилла операция на выбранном кластере {{product-name}}.

{% note warning %}

Находится в активной разработке, ещё не вся запланированная функциональность доступна.

{% endnote %}



## Полезные ссылки

- [Документация YQL]({{ yql-docs-root }}/{{ lang }}/yql/index{{ docs-revision-query }}) — полный справочник по синтаксису YQL
- [YQL провайдер YT Flow]({{source-root}}/yt/yql/providers/ytflow) — исходный код


## Прагмы {#pragmas}

Запрос YQL over Flow управляется через набор прагм, полный список см. в разделе [Справочник прагм](../../../yql/pragma-reference.md).

## Первый запрос {#first-query}

Пример: построчное преобразование [стрима](../../../concepts/glossary.md#stream-and-computation) (мап).

```yql
-- выбрать движок Flow
PRAGMA Engine = "ytflow";

-- кластер для внутренних таблиц пайплайна
PRAGMA Ytflow.Cluster = "{{flow-data-cluster}}";
-- кластер для ванилла операции
PRAGMA Ytflow.RuntimeCluster = "{{flow-runtime-cluster}}";
-- директория с пайплайнами
PRAGMA Ytflow.PipelineDirectory = "//home/my-project";
-- имя пайплайна
PRAGMA Ytflow.PipelineName = "my-pipeline";
-- число воркеров
PRAGMA Ytflow.WorkerCount = "1";

-- читать из входной очереди, трансформировать, писать в выходную
INSERT INTO
    {{flow-data-cluster}}.`//home/my-project/sink_queue`
SELECT
    string_field || "_processed" AS string_field,
    int64_field,
    EndsWith(string_field, "bar") AS predicate
FROM
    {{flow-data-cluster}}.`//home/my-project/source_queue`
WHERE int64_field > 1;
```

Запрос запускает пайплайн, который непрерывно обрабатывает сообщения из входной очереди и пишет результаты в выходную. Схемы выходных таблиц выводятся автоматически из запроса.

Описание возможностей YQL см. в разделе [Возможности](../../../yql/features.md).



## Как запустить {#how-to-run}

{% note info "Пререквизиты" %}

Нужно иметь права на чтение и запись во все упоминаемые в запросе директории, а также вычислительную квоту на кластере {{product-name}}, указанном как `Ytflow.RuntimeCluster`.

{% endnote %}

Есть два способа запустить запрос:

**Через UI {{product-name}}**: откройте вкладку **Queries** на рантайм кластере и выполните запрос.

**Через Python-клиент**:

```python
from yt.wrapper import YtClient

# любой продакшн кластер
client = YtClient('{{flow-data-cluster}}')

# запустить запрос и дождаться завершения
client.run_query(
    engine='yql',
    settings=dict(
        # рантайм кластер передаётся здесь
        cluster='{{flow-runtime-cluster}}',
    ),
    query='<YQL query>',
    sync=True,
)
```

После завершения запроса на кластере запустится пайплайн, который будет выполняться непрерывно. Если пайплайн с таким именем уже существует — он остановится с дообработкой всех внутренних потоков, после чего запустится новая версия.

## Мониторинг {#monitoring}

Для отслеживания работы запущенного пайплайна доступны:


- **Дашборд** — вкладка **Flow → Monitoring**.
- **Логи контроллера** (состояние воркеров, возможные проблемы):
  ```bash
   {{yt-cli}} --proxy <кластер-пайплайна> flow show-logs //home/my-project/my-pipeline
  ```
- **Логи джобов** — через ванилла операцию, доступную по ссылке из кубика `flowPublish` в графе пайплайна.

## См. также

- [Возможности](../../../yql/features.md)
- [Основные понятия](../../../concepts/glossary.md)
- [Коннекторы](../../../connectors/about.md)
