(() => {
    'use strict';

    // One RU/EN pair per topic, in display order. Check both search and suggestions.
    const examples = [
        ['Python API на примерах', 'Python API examples'],
        ['CREATE TABLE в YQL', 'CREATE TABLE syntax'],
        ['что такое Query Tracker', 'what is Query Tracker'],
        ['запуск Spark-задач', 'spark-submit'],
        ['как настроить SSO', 'how to set up SSO'],
        ['как импортировать из Hive', 'how to import from Hive'],
        ['JOIN в CHYT', 'JOIN in CHYT'],
        ['схема таблицы', 'data schema'],
        ['что такое FLYT', 'what is FLYT'],
        ['SPYT в Jupyter', 'SPYT in Jupyter'],
        ['YTsaurus Queue API', 'YTsaurus Queue API'],
        ['GROUP BY', 'GROUP BY'],
        ['запуск и остановка клики', 'creating a CHYT clique'],
        ['отладка программ MapReduce', 'debugging MapReduce'],
        ['порядок сообщений в Flow', 'message processing order'],
        ['как работает RemoteCopy', 'how to use RemoteCopy'],
        ['Structured Streaming', 'Structured Streaming'],
        ['Flink Connector YTsaurus', 'Flink SQL connector'],
        ['реплицированные таблицы', 'replicated tables'],
        ['INSERT INTO', 'INSERT INTO'],
        ['настройки клики CHYT', 'CHYT clique settings'],
        ['распределённые блокировки', 'distributed locks'],
        ['формат YSON во Flink', 'Flink YSON Formatter'],
        ['Python UDF в YQL', 'Python UDFs in YQL'],
        ['LIMIT и OFFSET', 'LIMIT and OFFSET'],
        ['проблемные сообщения Flow', 'failed messages in Flow'],
        ['yt-local', 'how to try YTsaurus'],
        ['укрупнение чанков', 'chunk auto-merge'],
        ['коннектор QYT', 'QYT connector'],
        ['SQL UDF в CHYT', 'user-defined SQL functions'],
    ];

    function mount() {
        const slot = document.querySelector('.yt-landing-search');
        if (!slot?.querySelector('input') || slot.querySelector('.yt-search-hint') || !examples.length) return;

        const en = document.documentElement.lang.startsWith('en');
        const hint = document.createElement('span');
        hint.className = 'yt-search-hint';
        hint.setAttribute('aria-hidden', 'true');
        const question = document.createElement('span');
        question.textContent = en ? 'What are you looking for?' : 'Что вы хотите найти?';
        const lead = document.createElement('span');
        lead.textContent = en ? 'For example,' : 'Например,';
        const query = document.createElement('span');
        query.className = 'yt-search-query';
        let index = 0;
        const text = document.createTextNode(examples[index][en ? 1 : 0]);
        query.append(text);
        query.addEventListener('animationiteration', () => {
            index = (index + 1) % examples.length;
            text.data = examples[index][en ? 1 : 0];
        });
        hint.append(question, ' ', lead, ' ', query);
        slot.append(hint);
    }

    // Viewer replaces the initial input with a search widget and can remount the page.
    function start() {
        new MutationObserver(mount).observe(document.documentElement, {childList: true, subtree: true});
        mount();
    }
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', () => requestAnimationFrame(start), {once: true});
    } else {
        requestAnimationFrame(start);
    }
})();
