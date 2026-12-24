# Тестирование в {{product-name}} Flow (C++)

{% note info %}

C++ [воркеры](../../../concepts/glossary.md#worker) на данный момент не имеют отдельного фреймворка для юнит-тестирования компьютейшенов: основной подход — запускать пайплайн целиком с конечными источниками данных. Пример теста можно найти в [examples/cpp/wait_click_join]({{source-root}}/yt/yt/flow/examples/cpp/wait_click_join). Если писать юнит тесты всё же необходимо, то можно выносить бизнес-логику из компьютейшнов в отдельные классы и писать юнит тесты уже на них.

{% endnote %}

{% include notitle [_](../testing-integration-body.md) %}

{% include notitle [_](../testing-test-param-body.md) %}

## См. также

- [Базовые правила выкатки](../../../devops/vanilla/releases.md#release-and-configure-basic-rules)
- [Тестирование (Java)](../../../java/testing.md)
- [Тестирование (Python)](../../../python/testing.md)
- [Быстрый старт (C++)](../../../cpp/getting-started.md)
- [Быстрый старт (Java)](../../../java/getting-started.md)
- [Быстрый старт (Python)](../../../python/getting-started.md)
