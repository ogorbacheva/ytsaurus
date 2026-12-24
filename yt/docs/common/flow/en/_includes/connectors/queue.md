# QYT Connector in {{product-name}} Flow

This connector works with {{product-name}} [queues]({{ core-docs-root }}/{{ lang }}/reference/dynamic-tables/queues{{ docs-revision-query }}) (QYT).

You can find the connector code [here]({{source-root}}/yt/yt/flow/library/cpp/connectors/queue).

## Reading from a Queue

When you read from a queue using the simplest method, messages arrive in [`Computation`](../../../concepts/glossary.md#stream-and-computation) with the same schema as the queue table rows.

By default, the message’s `event_time` and `system_time` are calculated based on the `$timestamp` column, which contains the YT timestamp of the row record (for more details, see the [documentation for ordered dynamic tables]({{ core-docs-root }}/{{ lang }}/reference/dynamic-tables/queues{{ docs-revision-query }})).
But if the queue has a column with metadata (see the static spec parameters for the source), the message’s `event_time` can be taken from the corresponding field. You can also get stream watermark information from the metadata.

The [source](../../../concepts/glossary.md#source) class is `NYT::NFlow::TQueueSource`.

Below are the source settings.

{% note info %}

The source is defined by the cluster and the queue path (`queue_path`). If you change them, the partitions are recreated and read again — see [Changing the Source](../../../connectors/about.md#source-change).

{% endnote %}

### Managing Consumer Lag

When you register a consumer for a queue, the consumer lag is set to the last stored data in the queue. So, after registration, if the policy for deleting old rows in the queue is 1 day, the lag will also be 1 day.

This behavior can lead to the following scenario: when you roll out a release, the data lag will be 1 day, and message processing will pause until the lag is processed.

You can avoid this in several ways:

#### 1. Using the Standard YT CLI

Use the standard YT CLI to set the consumer offsets to the desired values for each partition. This isn’t very convenient for the first read of a topic, because you need to know the value of the latest offset and set it for each [partition](../../../concepts/glossary.md#partition).

Here’s an example command:
```bash
{{yt-cli}} advance-queue-consumer --proxy {{flow-consumer-cluster}} //home/service/stable/consumer {{flow-data-cluster}}://home/source_service/Data/queue --partition-index 0 --new-offset 486482013
```

For more advanced options, check the YT documentation or use the `-h` parameter.



### Static spec

{% include notitle [_](../../../generated_docs/NYT_NFlow_TUnitedParameters_NYT_NFlow_TQueueSource.md) %}

### Dynamic spec

{% include notitle [_](../../../generated_docs/NYT_NFlow_TDynamicUnitedParameters_NYT_NFlow_TQueueSource.md) %}

## Writing to a Queue

To write messages to a queue in a [sink](../../../concepts/glossary.md#sink), send messages with the same schema as the table where you plan to write. You can also configure writing metadata to a special column to pass information about the message’s `event_time` and the stream watermark to queue readers.

There are two sink options: synchronous (`NYT::NFlow::TSyncQueueSink`) and asynchronous (`NYT::NFlow::TAsyncQueueSink`). Writing to a synchronous sink happens in the main transaction of the [epoch](../../../concepts/glossary.md#epoch). This is efficient, but you can only write to a queue on the main processing cluster. Writing to an asynchronous sink happens after the main epoch transaction, using messages stored in output messages. This is more resource-intensive, but you can write to a queue on any cluster.

### Choosing the output shard

Synchronous and asynchronous sinks support `tablet_index_expression` for an explicit tablet index and `tablet_index_routing_hash_expression` for routing by a key hash. For asynchronous writes, specify the target cluster in `queue_path` and `producer_path`; it may differ from the pipeline cluster.

To preserve an object's event order after a restart, keep its grouping key throughout the processing path, use strict distribution ordering (`distribution_ordering = strict`), and keep the tablet assignment stable. Routing does not order independent sources. Changing the tablet count or routing expression may change the object's assignment; an explicit `tablet_count` avoids automatic remapping after resharding. With `at_most_once_strategy` enabled, order across a job handoff is not guaranteed and messages may be dropped.

### Parameters for synchronous sink specs

#### Static spec

{% include notitle [_](../../../generated_docs/NYT_NFlow_TUnitedParameters_NYT_NFlow_TSyncQueueSink.md) %}

#### Dynamic spec

{% include notitle [_](../../../generated_docs/NYT_NFlow_TDynamicUnitedParameters_NYT_NFlow_TSyncQueueSink.md) %}

### Parameters for asynchronous sink specs

#### Static spec

{% include notitle [_](../../../generated_docs/NYT_NFlow_TUnitedParameters_NYT_NFlow_TAsyncQueueSink.md) %}

#### Dynamic spec

{% include notitle [_](../../../generated_docs/NYT_NFlow_TDynamicUnitedParameters_NYT_NFlow_TAsyncQueueSink.md) %}



## See also

- [List of Connectors](../../../connectors/about.md)
- [Spec and DynamicSpec](../../../concepts/spec.md)