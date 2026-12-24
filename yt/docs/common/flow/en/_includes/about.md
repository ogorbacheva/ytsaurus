# What is {{product-name}} Flow?


{% include notitle [Flow logo](../../../ru/common/_includes/logo.md) %}


{{product-name}} Flow is a framework for streaming cross-DC event processing with exactly-once guarantees within the {{product-name}} ecosystem. It offers APIs for [C++](../../cpp/getting-started.md), [Java](../../java/getting-started.md), [Kotlin](../../kotlin/getting-started.md), [Python](../../python/getting-started.md), and [Go](../../go/getting-started.md), and supports declarative pipeline descriptions in [YQL](../../yql/getting-started.md).

Its closest external counterparts are [Google Cloud Dataflow](https://cloud.google.com/products/dataflow?skip_cache=true%22%22) and [Apache Flink](https://flink.apache.org/).

The system is under active development, but more than ten teams have already built their production processes on it. The system can reliably:

- Handle loads exceeding 100 GB/s or 1 million events per second.
- Support 150+ logical pipeline nodes.

## Contacts {#contact}


For any issues with {{product-name}} Flow, open a [GitHub Issue](https://github.com/ytsaurus/ytsaurus/issues).


## System properties {#properties}

<!-- Supported order of properties: product-relevant, technical guarantees, infrastructure. -->

- Native support for multi-stage [pipelines](../../concepts/glossary.md#pipeline). As a result, you get simpler deployment and system management.
- Support for [watermarks](../../concepts/watermarks.md) and [timers](../../concepts/timers.md).
- [Exactly-once semantics](../../concepts/guarantees.md) for event processing by default.
- Typical event processing latency under stable operation: 1s–10s.
- Automatic balancing of [partitions](../../concepts/glossary.md#partition) across machines.
- Fault tolerance: the pipeline survives the failure of individual machines and data centers.
- Ability to implement business logic in [C++](../../cpp/getting-started.md), [Java](../../java/getting-started.md), [Kotlin](../../kotlin/getting-started.md), [Python](../../python/getting-started.md), [Go](../../go/getting-started.md), and [YQL](../../yql/getting-started.md).
- Support for [stateful processing](../../concepts/stateful.md) with persistent state in {{product-name}} dynamic tables.
- Support for running in {{product-name}}.

{% include [Language choice](language-choice.md) %}

## Target system properties {#target-properties}

- Smart planning of the entire pipeline, taking into account CPU/RAM consumption of individual pipeline nodes and shared resources (common caches, databases, etc.) used by multiple nodes.
- Ability to run pipelines on clusters with thousands of nodes or more.
- Minimal downtime when nodes, DCs, or clusters fail, as well as during updates.

## See also {#see-also}

- [Getting started](../../start.md)
- [Quick start](../../quickstart.md)
- [Basic concepts](../../concepts/glossary.md)
- [Task examples](../../tasks.md)
- [Flow releases](https://github.com/ytsaurus/ytsaurus/releases?q=tag%3Aflow%2F0&expanded=true)

