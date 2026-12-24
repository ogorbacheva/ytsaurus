# Configuring Task proxy for SPYT

{% note info %}

To work with Task proxy, the cluster administrator must first [deploy]({{core-docs-root}}/{{lang}}/how-to-guides/install-task-proxy{{docs-revision-query}}) this component.

{% endnote %}

For Spark UI to work through Task proxy, when launching a Standalone cluster, you need to enable the special configuration flag `spark.ui.reverseProxy`. To do this, add launch parameters:

```bash
spark-launch-yt ... --params '{"spark_conf"={"spark.ui.reverseProxy"="true"}}'
```

If the cluster is already running without this flag, to fix the UI operation, it will need to be restarted with the required parameter.
