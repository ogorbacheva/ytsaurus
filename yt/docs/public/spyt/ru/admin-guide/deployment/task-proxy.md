# Настройка task proxy для SPYT

{% note info %}

Чтобы можно было работать c task-прокси, администратор кластера должен предварительно [развернуть]({{core-docs-root}}/{{lang}}/how-to-guides/install-task-proxy{{docs-revision-query}}) этот компонент.

{% endnote %}

Чтобы Spark UI работал через task-прокси, при запуске Standalone кластера необходимо включить специальный флаг конфигурации `spark.ui.reverseProxy`. Для этого добавьте параметры запуска:

```bash
spark-launch-yt ... --params '{"spark_conf"={"spark.ui.reverseProxy"="true"}}'
```

Если кластер уже запущен без этого флага, для исправления работы UI его потребуется перезапустить с нужным параметром.
