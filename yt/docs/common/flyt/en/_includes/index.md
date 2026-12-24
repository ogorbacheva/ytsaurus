# Overview

FLYT is a project for integrating [Apache Flink](https://flink.apache.org/) with {{product-name}}. It lets you use Flink for streaming and batch data processing, reading data from {{product-name}} and writing results back in real time.

## Components {#components}

- [flink-connector-ytsaurus](../../reference/flink-connector-ytsaurus.md) — Apache Flink connector for sorted dynamic tables in {{product-name}}; supports writes, reading bounded streams, and Lookup operations;
- [flink-yson](../../reference/flink-yson.md) — formatter for working with [YSON]({{ core-docs-root }}/{{ lang }}/reference/storage/yson{{ docs-revision-query }}) in Flink jobs.

## Getting Started {#getting-started}

If you are new to FLYT, start with the [Quick Start](../../reference/flink-connector-ytsaurus.md#quick-start-guide) section in the connector documentation.
