---
metadata:
    - property: 'og:title'
      content: 'Настройка внешнего доступа к {{product-name}}'
    - property: 'og:description'
      content: 'Инструкции ниже описывают, как настроить внешний доступ к {{product-name}}, развёрнутому в кластере Kubernetes'
    - property: 'og:type'
      content: 'article'
    - property: 'og:url'
      content: '{{spyt-docs-root}}/{{lang}}/admin-guide/deployment/tcp-proxy{{docs-revision-query}}'
    - property: 'article:tag'
      content: 'k8s'
    - property: 'article:modified_time'
      content: '2026-03-17T20:00:00+03:00'
    - property: 'article:author'
      content: 'Горбачева Олеся'
---

# Как настроить доступ к SPYT {#spyt-access}

Для работы SPYT в режиме [Standalone](../../concepts/cluster.md#spark-standalone) внешний драйвер Spark должен соединяться напрямую со Spark-воркерами. Эти воркеры запускаются не как отдельные поды Kubernetes, а как процессы внутри [Vanilla-джобов]({{core-docs-root}}/{{lang}}/reference/data-processing/operations/vanilla{{docs-revision-query}}) {{product-name}}. Стандартные сетевые абстракции Kubernetes (Services) не умеют адресовать трафик внутрь таких процессов.

Для проксирования таких соединений используется `tcp_proxy`. Это компонент {{product-name}}, который знает, на какой ноде и на каком порту запустился конкретный процесс воркера, и умеет пробросить туда трафик снаружи &mdash; на основе таблиц в Кипарисе `//sys/tcp_proxies/routes`.

Чтобы настроить `tcp_proxy`:

1. Убедитесь, что порты, на которых работает `tcp_proxy` (по умолчанию 32000–32019), открыты через Kubernetes-сервисы (NodePort или LoadBalancer).
2. Пропишите внешние адреса этих портов в атрибут `//sys/tcp_proxies/routes/<proxy_role>/@external_addresses` в Кипарисе.

Это позволит драйверу Spark использовать `tcp_proxy` как посредника для связи с внутренними воркерами.

Пример:

```bash
yt set //sys/tcp_proxies/routes/default/@external_addresses '["node1.example.com:32000"; "node2.example.com:32000"]'
```
