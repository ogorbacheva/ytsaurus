# Static tables in {{product-name}} Flow

Connector to [static tables in {{product-name}}]({{ core-docs-root }}/{{ lang }}/concepts/storage/static-tables{{ docs-revision-query }}).

The connector code is [here]({{source-root}}/yt/yt/flow/library/cpp/connectors/static_table).

Static tables are a special type of source. They don’t have [partitions](../../../concepts/glossary.md#partition) initially, their rows don’t have write timestamps, and the tables themselves are usually immutable with no incremental writes. At the same time, you often need to read an endless sequence of tables. Also, “writes” to this source come in very large blocks, so you must read from it with rate limiting to avoid taking resources away from more important [sources](../../../concepts/glossary.md#source) in the [pipeline](../../../concepts/glossary.md#pipeline).

Because of this, the main challenge with this source lies in the [controller](../../../concepts/glossary.md#controller), which needs to figure out which tables to read, which timestamps ([SystemTimestamp](../../../concepts/glossary.md#timestamps-and-watermarks), [EventTimestamp](../../../concepts/glossary.md#timestamps-and-watermarks)) to choose for them, what to do if a table unexpectedly disappears, and so on.

### Planned read timestamps {#planned-timestamps}

Set `use_planned_timestamps = %true` to use each row's planned read time for both message timestamps. Plans survive restarts and rate changes; switching replicas or rereading starts a new plan at the current time. Changing this option after stopping also affects the unfinished table. Planned timestamps may be in the future; timestamps below an already published watermark are late.

### Source settings

Source class: `NYT::NFlow::NStaticTableConnector::TSource`.

##### Static spec:

{% include [NYT_NFlow_TUnitedParameters_NYT_NFlow_NStaticTableConnector_TSource](../../../generated_docs/NYT_NFlow_TUnitedParameters_NYT_NFlow_NStaticTableConnector_TSource.md) %}

##### Dynamic spec:

{% include [NYT_NFlow_TDynamicUnitedParameters_NYT_NFlow_NStaticTableConnector_TSource](../../../generated_docs/NYT_NFlow_TDynamicUnitedParameters_NYT_NFlow_NStaticTableConnector_TSource.md) %}

## Static tables as pipeline output {#output}

- Static tables are not suitable for exchanging data between pipelines: they are written in large blocks, rows have no write time, and the reading pipeline gets the data with a large and uneven delay. Use [queues](../../../connectors/queue.md) to connect pipelines.
- A general-purpose pipeline cannot write to static tables efficiently: writes follow the computation commits, so a large stream turns into many small tables or master transactions. The [`TArrivalOrderTableSink`](#arrival-order-sink) sink is meant for a small stream.
- Moving messages from a queue to static tables can be done efficiently with the [static table export](../../../extensions/static-table-export.md) extension. It writes one table per time window, every message exactly once.

### Writing to static tables in arrival order {#arrival-order-sink}

Sink class: `NYT::NFlow::NStaticTableConnector::TArrivalOrderTableSink`.

The sink creates a continuous sequence of tables with a fixed `table_period` step. A non-empty current slot is closed either at the time boundary or when `max_row_count`/`max_data_weight` is reached; closing by limit also shifts the next logical timestamp by one period, so the sequence can run ahead of the wall clock. While the sequence is ahead of the wall clock, closing by time doesn’t happen: an incomplete batch is written only once the wall clock catches up with the current logical timestamp, and a restart doesn’t reset this, because the lag is kept in external state. The size of the delay is proportional to the burst: the number of slots closed by limit multiplied by `table_period`. An empty slot `T` is created strictly in order, only if `T <= wall clock` and the known non-zero system watermark of the input stream is strictly greater than `T + table_period`. A watermark equal to the boundary is therefore not enough, and empty tables aren’t created in the future.

The table and the progress are committed in a single master transaction. The progress is kept in the `@progress` attribute of the `output_directory` itself and contains the owner `(pipeline, computation, sink id)`, the shared table sequence, and a separate frontier `(system_timestamp, message_id)` for each partition. All partitions share one table sequence, and the frontier is used for deduplication during replay: with a partially covered replay, the sink writes only the uncovered tail without restarting the job. The delivery callback is invoked only after a successful external commit and the next Flow commit. Progress writers are separated by a shared lock with the `progress` attribute key, so creating output tables in the same directory isn’t blocked.

Each sink needs its own `output_directory`: if a different owner is recorded in the attribute, the sink fails with an error and asks you to delete the attribute manually. Before handing the directory over to another pipeline, stop the writing pipeline; the new owner continues the grid after the most recent table in the directory. The sink doesn’t accept a directory with children that have no `table_timestamp` attribute: it fails with an error until they are removed. In particular, the main and DLQ sinks of one reader must write to different directories. A partition’s frontier is deleted as soon as its `system_timestamp` drops below the system watermark of the input stream: by that moment the partition has certainly delivered everything it produced, so its frontier is no longer needed.

The `output_directory` can be located on a cluster other than the pipeline’s cluster. The mandatory `table_ttl` parameter bounds the lifetime of the output tables: the Cypress `expiration_time` set on each table is `max(table_timestamp, table-creation time) + table_ttl`, not simply `table_timestamp + table_ttl` — a catch-up table whose `table_timestamp` already lies further in the past than `table_ttl` is clamped to expire `table_ttl` after it’s created instead of expiring immediately. While the table sequence tracks wall-clock time, this keeps the directory to at most `table_ttl / table_period` tables; a burst of catch-up tables created close together can keep more than that alive at once, since the clamp gives them all roughly the same expiration. A spec with a `table_ttl / table_period` ratio greater than 40000 is rejected because of the Cypress limit on the number of children.

The sink requires exactly one input stream with increasing `MessageId` values within it, so it applies to `Transform` and `SwiftOrderedSource` modes. A partition is identified by `SourceKey` if present, and by `PartitionId` otherwise. The schema of the output tables is taken from the input stream. By default, the message weight for the `max_data_weight` limit equals the message size; the optional `data_weight_column` (type `int64` or `uint64`, non-negative values) sets a custom weight, and a `null` in it means the message size. The initialization and commit transaction is retried until it succeeds or the job is aborted. Creating empty tables before any input arrives requires a sink-initialization API that process functions don’t currently expose; if that behavior is mandatory, file a separate API-extension request instead of creating a raw Computation.

##### Static spec:

{% include [NYT_NFlow_TUnitedParameters_NYT_NFlow_NStaticTableConnector_TArrivalOrderTableSink](../../../generated_docs/NYT_NFlow_TUnitedParameters_NYT_NFlow_NStaticTableConnector_TArrivalOrderTableSink.md) %}

##### Dynamic spec:

{% include [NYT_NFlow_TDynamicUnitedParameters_NYT_NFlow_NStaticTableConnector_TArrivalOrderTableSink](../../../generated_docs/NYT_NFlow_TDynamicUnitedParameters_NYT_NFlow_NStaticTableConnector_TArrivalOrderTableSink.md) %}

## Reading a sequence of static tables {#static-table-sequence}

The `static_table` source reads a sequence of static tables and emits their rows as ordinary input messages to a computation, just like a queue source. Set `tables_path` to the directory containing the tables, or provide an explicit list in `tables`. Source settings determine the read order and timestamps; the dynamic spec controls the read rate (see above).

## Periodic full-state reloads (full states) {#reference-datasets} {#alternatives} {#import-into-state} {#alt-key-visitor}

Periodic full-state reloads (full states) are a scenario where a batch process periodically prepares the complete state of a reference dataset in a static table, and a streaming pipeline uses it when processing events. Below, each complete version is called a snapshot. Each snapshot fully defines the reference values: a key absent from it no longer has a value from this dataset. If the data is copied into the pipeline’s own state, an absent key requires clearing the corresponding field while preserving other state fields.

Below are several suggested ways to implement this scenario. This list is not exhaustive; for most tasks, we recommend key visitor synchronization.

#|
|| **Method** | **How data is updated** | **What happens to a missing key** | **Applicability and cost** ||
|| Loading snapshots through a stream<br>Examples: [C++]({{source-root}}/yt/yt/flow/examples/cpp/static_table_join), [Python]({{source-root}}/yt/yt/flow/examples/python/static_table_join), [Java]({{source-root}}/yt/yt/flow/examples/java/static_table_join), [Kotlin]({{source-root}}/yt/yt/flow/examples/kotlin/static_table_join), [Go]({{source-root}}/yt/yt/flow/examples/go/static_table_join) | a `static_table` source emits rows; user logic writes the field into state | the application separately clears the field after loading or expires it | each row needs processing; no reload work without new snapshots, but expiration cleanup typically needs a key visitor over the computation’s own state by its primary key ||
|| [Key visitor with an external static table](../../../concepts/key_visitor.md#static-table-joiner) | a periodic scan updates a field in the computation’s own state from a completed table | the visit handler clears the field if the row is absent from the table | recommended for most tasks; predictable scan cost that continues even without new snapshots ||
|| [Dynamic table lookup through a symlink](#alt-dyntable-symlink) | the user prepares a dynamic table from the snapshot and switches the symlink; the pipeline reads it as external state | the next read from the new table returns an absent row; no field copy is maintained in the computation’s own state | lookups during stream processing are sufficient; the supplier needs a tablet cell bundle and a table resharded in advance for the expected load ||
|| [Embedded DB and deploy via Resource](#alt-embedded-db) | a batch process builds a local DB; Resource delivers a new version to workers | once the new DB version is loaded, a key absent from it is no longer found | no network lookup calls; size is limited by worker resources, and the user manages DB building and delivery ||

|#

Loading snapshots through a stream and synchronizing through key visitor update the field in the computation’s own state gradually. Dynamic table lookup through a symlink switches the external data source; when processing sees the new table depends in part on caching.

### Conversion to a dynamic table + symlink for external state {#alt-dyntable-symlink}

A user-managed batch process prepares a separate **sorted dynamic table** from the complete static snapshot, for example `…/reference.vN`, and mounts it for reading. Once the new version is fully prepared, the user switches the Cypress symlink `…/current` to that table. The pipeline accesses the fixed `…/current` path through the read-only external state joiner `TSimpleExternalStateJoiner`.

When processing an incoming event, the computation obtains the external table row for the event’s key. If the key is absent from the new table, reading that version returns empty external state. This scheme does not require reloading the reference dataset into the computation’s own state or separately deleting missing values from it. If the application stores a copy of the field anyway, it must manage updates and cleanup separately; keys without incoming events will not update themselves.

The drawback of this method is that the data supplier must prepare the dynamic table for the pipeline’s lookup load. The supplier needs a [tablet cell bundle]({{ core-docs-root }}/{{ lang }}/concepts/dynamic-tables/concepts{{ docs-revision-query }}), and the table must be resharded in advance and provisioned for the expected request load. Merely converting a static table to a dynamic one and mounting it is not sufficient.

The table’s key schema must match `group_by_schema`, including computed column expressions. All versions must retain compatible schemas. The pipeline reads the table only; the user manages table preparation, mounting, and symlink switching.

By default, the joiner’s TTL cache is disabled (`cache.ttl = 0`): a key is loaded when needed, the loaded value is reused within the epoch, and a new read is required after the epoch ends. Set `external_state_joiners.<name>.parameters.cache.ttl` in the dynamic spec to reuse values across epochs. After a symlink switch, cached values may then remain unchanged until the TTL expires and the next read occurs. Switching the symlink does not switch all keys and partitions to the new version simultaneously.

Joiner configuration within the computation:

```yson
"external_state_joiners" = {
    "/reference" = {
        "external_state_joiner_class_name" = "NYT::NFlow::TSimpleExternalStateJoiner";
        "parameters" = {
            "path" = "<cluster=primary>//path/to/reference/current";
        };
    };
};
```

See [TSimpleExternalStateJoiner](../../../cpp/state.md#simple-external-state-joiner) for interface and caching details. Examples of stream processing with external state lookup:

- C++: [`examples/cpp/external_state_join`]({{source-root}}/yt/yt/flow/examples/cpp/external_state_join)
- Python: [`examples/python/external_state_join`]({{source-root}}/yt/yt/flow/examples/python/external_state_join)
- Java: [`examples/java/external_state_join`]({{source-root}}/yt/yt/flow/examples/java/external_state_join)
- Kotlin: [`examples/kotlin/external_state_join`]({{source-root}}/yt/yt/flow/examples/kotlin/external_state_join)
- Go: [`examples/go/external_state_join`]({{source-root}}/yt/yt/flow/examples/go/external_state_join)

### Embedded DB and deploy via Resource {#alt-embedded-db}

If the entire reference dataset fits in the worker’s memory or on its local SSD, and you need access with absolutely no network calls, it makes sense to build it as an **embedded DB**: the batch process deploys a ready file or directory, and the pipeline loads it as a local lookup engine directly inside the job process.



Advantages: **zero network calls** on the join, minimal lookup latency (only local disk/memory), and complete independence from external KV services. Disadvantages: volume is limited by the worker’s resources; the DB format, its schema, and version compatibility are the team’s responsibility; you must manage the delivery of new versions (Resource, redeployment, integrity checks) yourself. This approach suits relatively small reference datasets (a few gigabytes) that don’t update often.



## See also

- [List of connectors](../../../connectors/about.md)
- [Sorted Dynamic Table](../../../connectors/sorted-dynamic-table.md)
- [Stateful computations](../../../concepts/stateful.md)
- [Reading through the job proxy in vanilla](../../../devops/vanilla/initial-deploy.md#job-proxy-readers)
