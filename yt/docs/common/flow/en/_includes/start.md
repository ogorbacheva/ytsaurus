# Getting started with {{product-name}} Flow

This section walks you through the steps to implement and run your own pipeline in Flow.

{% include [Language choice](language-choice.md) %}

## General plan

No matter which language you choose, creating a pipeline involves the following steps:

1. **Try the [Quick start](../../quickstart.md)** — run the C++ Word Count pipeline to get familiar with the Flow infrastructure.

2. **Review the basic concepts**. Read the [glossary](../../concepts/glossary.md) to understand the Flow model: pipelines, streams, computations, and messages.

3. **Study the concepts**. Get to know [Computation](../../concepts/computation.md), [Watermarks and Timers](../../concepts/watermarks.md), and [Stateful processing](../../concepts/stateful.md), as well as the [guarantees](../../concepts/guarantees.md) provided by the system.

4. **Explore examples** in your chosen language:
   - C++: [WordCount](../../cpp/examples/word_count.md), [Shuffle](../../cpp/examples/shuffle.md), [WaitClickJoin](../../cpp/examples/wait_click_join.md)
   - Java: [WordCount](../../java/examples/wordcount.md), [Shuffle](../../java/examples/shuffle.md), [WaitClickJoin](../../java/examples/wait_click_join.md)
   - Python: [WordCount](../../python/examples/wordcount.md), [Shuffle](../../python/examples/shuffle.md), [WaitClickJoin](../../python/examples/wait_click_join.md)
   - Go: [WordCount](../../go/examples/wordcount.md), [Shuffle](../../go/examples/shuffle.md), [WaitClickJoin](../../go/examples/wait_click_join.md)
   - YQL: [Quick start](../../yql/getting-started.md)

5. **Check out the available [connectors](../../connectors/about.md)** — queues, static tables, and others.

6. **Describe the pipeline spec** in YSON format. In addition to the examples, the [Spec & DynamicSpec](../../concepts/spec.md) section will help you.

7. **Implement your business logic** in the language you’ve chosen, following the relevant quick start guide.

8. **Create the necessary objects in {{product-name}}** — tables, queues, and the pipeline.

9. **Write tests**. Follow the instructions for your programming language:
   - [C++](../../cpp/testing.md)
   - [Java](../../java/testing.md)
   - [Python](../../python/testing.md)
   - [Go](../../go/testing.md)

10. **Run the pipeline** and inspect its state with `yt flow get-pipeline-state <pipeline_path>`. For release rules, read [Release and table change rules](../../devops/vanilla/releases.md#release-and-configure-basic-rules).

## See also

- [About Flow](../../about.md)
- [Quick start](../../quickstart.md)
- [Basic concepts](../../concepts/glossary.md)
- [Connectors](../../connectors/about.md)

