# Что такое SPYT

{% include notitle [SPYT](../common/_includes/getting-started/overview-p1.md) %}

## Возможности SPYT { #what-is-spyt }

SPYT powered by Apache Spark позволяет запускать Spark-кластер на вычислительных мощностях {{product-name}}. Кластер запускается в [Vanilla-операции {{product-name}}]({{core-docs-root}}/{{lang}}/reference/data-processing/operations/vanilla{{docs-revision-query}}), затем забирает некоторое количество ресурсов из квоты и занимает их постоянно. Spark может читать как [статические]({{core-docs-root}}/{{lang}}/concepts/storage/static-tables{{docs-revision-query}}), так и [динамические таблицы {{product-name}}]({{core-docs-root}}/{{lang}}/concepts/dynamic-tables/overview{{docs-revision-query}}), делать на них расчеты и писать результат в статическую таблицу.

{% include [SPYT](../common/_includes/getting-started/overview-p2.md) %}
