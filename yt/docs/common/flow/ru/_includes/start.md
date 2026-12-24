# С чего начать в {{product-name}} Flow

В этом разделе пошагово описано, как во Flow реализовать и запустить свой собственный пайплайн.

{% include [Выбор языка](language-choice.md) %}

## Общий план



Независимо от выбранного языка, создание пайплайна включает следующие шаги:

1. **Попробуйте [Быстрый старт](../../quickstart.md)** — запустите пример C++ Word Count, чтобы познакомиться с инфраструктурой Flow.

2. **Ознакомьтесь с основными понятиями**. Прочитайте [глоссарий](../../concepts/glossary.md), чтобы понять модель Flow: пайплайны, потоки, компьютейшены, сообщения.

3. **Изучите концепции**. Разберитесь с [Computation](../../concepts/computation.md), [Watermarks и Timers](../../concepts/watermarks.md) и [Stateful-обработкой](../../concepts/stateful.md), а также предоставляемыми системой [гарантиями](../../concepts/guarantees.md).

4. **Изучите примеры** на выбранном языке:
   - C++: [WordCount](../../cpp/examples/word_count.md), [Shuffle](../../cpp/examples/shuffle.md), [WaitClickJoin](../../cpp/examples/wait_click_join.md)
   - Java: [WordCount](../../java/examples/wordcount.md), [Shuffle](../../java/examples/shuffle.md), [WaitClickJoin](../../java/examples/wait_click_join.md)
   - Python: [WordCount](../../python/examples/wordcount.md), [Shuffle](../../python/examples/shuffle.md), [WaitClickJoin](../../python/examples/wait_click_join.md)
   - Go: [WordCount](../../go/examples/wordcount.md), [Shuffle](../../go/examples/shuffle.md), [WaitClickJoin](../../go/examples/wait_click_join.md)
   - YQL: [Быстрый старт](../../yql/getting-started.md)

5. **Ознакомьтесь с доступными [коннекторами](../../connectors/about.md)** — очереди, статические таблицы и др.

6. **Опишите спеку пайплайна** в формате YSON. Помимо примеров, вам поможет раздел [Spec & DynamicSpec](../../concepts/spec.md).

7. **Реализуйте бизнес-логику** на выбранном языке, следуя соответствующему руководству по быстрому старту.

8. **Создайте необходимые объекты в {{product-name}}** — таблицы, очереди, пайплайн.

9. **Напишите тесты.** Следуйте инструкциям для выбранного языка программирования:
   - [C++](../../cpp/testing.md)
   - [Java](../../java/testing.md)
   - [Python](../../python/testing.md)
   - [Go](../../go/testing.md)

10. **Запустите пайплайн** и проверьте его состояние командой `yt flow get-pipeline-state <pipeline_path>`. Перед выкаткой прочитайте [Правила выкатки и изменения таблиц](../../devops/vanilla/releases.md#release-and-configure-basic-rules).

## См. также

- [О Flow](../../about.md)
- [Быстрый старт](../../quickstart.md)
- [Основные понятия](../../concepts/glossary.md)
- [Коннекторы](../../connectors/about.md)

