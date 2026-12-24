# Что такое {{product-name}} Flow?


{% include notitle [Flow logo](logo.md) %}


{{product-name}} Flow &mdash; это фреймворк для потоковой кросс-ДЦ обработки событий с гарантиями exactly-once в рамках экосистемы {{product-name}} с API для [C++](../../cpp/getting-started.md), [Java](../../java/getting-started.md), [Kotlin](../../kotlin/getting-started.md), [Python](../../python/getting-started.md), [Go](../../go/getting-started.md), а также поддержкой декларативного описания пайплайнов на [YQL](../../yql/getting-started.md).

Ближайшими внешними аналогами являются [Google Cloud Dataflow](https://cloud.google.com/products/dataflow?skip_cache=true%22%22) и [Apache Flink](https://flink.apache.org/).

Система находится в активной разработке, однако на её основе построили свои продакшн процессы более десяти команд. Система точно умеет:

- Справляться с нагрузкой свыше 100&nbsp;ГБ/с или 1 млн событий в секунду.
- Поддерживать 150+ логических узлов пайплайна.

## Контакты {#contact}


При любых сложностях с {{product-name}} Flow создавайте [GitHub Issues](https://github.com/ytsaurus/ytsaurus/issues).


## Свойства системы {#properties}

<!-- Поддерживаемый порядок свойств: продуктово-значимые, технические гарантии, инфраструктурные. -->

- Нативная поддержка многоэтапных [пайплайнов](../../concepts/glossary.md#pipeline). Как следствие &mdash; более простой деплой и управление системой.
- Поддержка [вотермарков](../../concepts/watermarks.md) и [таймеров](../../concepts/timers.md).
- [Exactly-once семантика](../../concepts/guarantees.md) обработки событий по умолчанию.
- Характерная задержка обработки событий при стабильной работе: 1с &mdash; 10с.
- Автоматическая балансировка [партиций](../../concepts/glossary.md#partition) по машинам.
- Отказоустойчивость: пайплайн переживает выпадение отдельных машин и датацентров.
- Возможность реализации бизнес-логики на [C++](../../cpp/getting-started.md), [Java](../../java/getting-started.md), [Kotlin](../../kotlin/getting-started.md), [Python](../../python/getting-started.md), [Go](../../go/getting-started.md) и [YQL](../../yql/getting-started.md).
- Поддержка [stateful-обработки](../../concepts/stateful.md) с персистентным состоянием в динамических таблицах {{product-name}}.
- Поддержка запуска и в {{product-name}}.

{% include [Выбор языка](language-choice.md) %}

## Целевые свойства системы {#target-properties}

- Умное планирование всего пайплайна целиком, с учётом CPU/RAM потребления как отдельных узлов пайплайнов, так и с учётом существования разделяемых между несколькими узлами ресурсов (общие кеши, базы и т. п.).
- Возможность запуска пайплайнов на кластерах в тысячи нод и более.
- Минимальные даунтаймы при выпадении нод, ДЦ, кластеров, а также при обновлениях.

## См. также {#see-also}

- [С чего начать](../../start.md)
- [Быстрый старт](../../quickstart.md)
- [Основные понятия](../../concepts/glossary.md)
- [Примеры задач](../../tasks.md)
- [Релизы Flow](https://github.com/ytsaurus/ytsaurus/releases?q=tag%3Aflow%2F0&expanded=true)

