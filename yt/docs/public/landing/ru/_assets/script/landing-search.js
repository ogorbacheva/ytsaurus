(() => {
    'use strict';

    const installation = Symbol.for('ytsaurus.landing.search');
    if (window[installation]) return;
    window[installation] = true;

    const widgetSelector = '.dc-search-suggest__wrapper';
    let mounted;

    // Viewer can hide the entire right column during search. Keep the two
    // glyphs in the header grid, independent of the Viewer's button list.
    const settingsSelector = '.pc-desktop-navigation__buttons button:is([aria-label="Настройки"], [aria-label="Settings"])';
    const languageSelector = '.pc-desktop-navigation__buttons button:is([aria-label="Язык"], [aria-label="Language"])';
    let searchActions;
    function updateSearchActions(slot, english) {
        const wrapper = document.querySelector('.pc-desktop-navigation__wrapper');
        if (searchActions?.group.isConnected && searchActions.slot === slot &&
                searchActions.english === english && searchActions.wrapper === wrapper) return;
        searchActions?.group.remove();
        searchActions = null;
        if (!slot || !wrapper) return;
        const group = document.createElement('div');
        group.className = 'yt-search-actions';
        for (const selector of [settingsSelector, languageSelector]) {
            const control = wrapper.querySelector(selector);
            const icon = control?.querySelector('svg');
            if (!icon) return;
            const button = document.createElement('button');
            button.type = 'button';
            button.setAttribute('aria-label', control.getAttribute('aria-label'));
            button.append(icon.cloneNode(true));
            button.addEventListener('mousedown', (event) => event.preventDefault());
            button.addEventListener('click', () => {
                // Blur first so Viewer can restore the native popup anchor.
                slot.querySelector('input')?.blur();
                requestAnimationFrame(() => {
                    const live = wrapper.querySelector(selector);
                    live?.focus({preventScroll: true});
                    live?.click();
                });
            });
            group.append(button);
        }
        searchActions = {group, wrapper, slot, english};
        wrapper.append(group);
    }

    // The field can be replaced while the Viewer loads. Resolve the current
    // input on each click, leaving caret placement and popup controls native.
    document.addEventListener('click', (event) => {
        const slot = event.target.closest('.yt-landing-search');
        if (!slot || event.target.closest(
            'input, button, a, [role="button"], [role="option"], [role="listbox"], .dc-search-suggest__popup'
        )) return;
        slot.querySelector('input')?.focus({preventScroll: true});
    }, true);

    // The Viewer widget has moved out of the header. A client-side transition
    // would unmount it from its old parent. Load the results page directly,
    // but let the widget handle Enter on a highlighted suggestion.
    document.addEventListener('keydown', (event) => {
        if (event.key !== 'Enter' || event.isComposing || event.repeat || event.defaultPrevented) return;
        const input = event.target;
        if (!input.matches?.('.yt-landing-search input')) return;
        if (input.getAttribute('aria-activedescendant')) return;
        if (event.altKey || event.ctrlKey || event.metaKey || event.shiftKey) return;
        event.preventDefault();
        event.stopPropagation();
        const query = input.value.trim();
        if (!query) return;
        const current = new URL(window.location.href);
        // The navigation links to /ru and /en without a trailing slash.
        if (/\/(ru|en)$/.test(current.pathname)) current.pathname += '/';
        const target = new URL('./docs-viewer/search', current);
        target.searchParams.set('query', query);
        for (const key of ['revision', 'version']) {
            if (current.searchParams.get(key)) {
                target.searchParams.set(key, current.searchParams.get(key));
                break;
            }
        }
        window.location.assign(target.href);
    }, true);

    function transferInput(previous, next, focused) {
        const {value, selectionStart, selectionEnd} = previous;
        if (value !== next.value) {
            // Let the Viewer's controlled field observe a query typed during loading.
            const setter = Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value').set;
            setter.call(next, value);
            next.dispatchEvent(new Event('input', {bubbles: true}));
        }
        if (!focused) return;
        next.focus({preventScroll: true});
        if (selectionStart !== null) next.setSelectionRange(selectionStart, selectionEnd);
    }

    function update() {
        const slot = document.querySelector('.yt-landing-search');
        const header = document.querySelector('.pc-desktop-navigation__right');
        const english = document.documentElement.lang.startsWith('en');
        updateSearchActions(slot, english);
        if (mounted && (mounted.slot !== slot || mounted.header !== header ||
                mounted.english !== english || (mounted.origin && !mounted.origin.isConnected))) {
            const {widget, origin, placeholder, initial} = mounted;
            if (widget) {
                const input = widget.querySelector('input');
                const focused = input && document.activeElement === input;
                if (input) input.placeholder = placeholder;
                if (origin.isConnected) origin.prepend(widget);
                if (mounted.slot === slot) {
                    slot.replaceChildren(initial);
                    if (input) transferInput(input, initial, focused);
                }
            }
            mounted = null;
        }
        if (!slot || !header) return;
        if (!mounted) {
            const initial = slot.querySelector('input');
            if (!initial) return;
            mounted = {slot, header, english, initial};
            // The native language switch replaces /ru/ or /en/ in the URL.
            // Header links can omit the last slash, including in PR previews.
            const url = new URL(window.location.href);
            if (/\/(ru|en)$/.test(url.pathname)) {
                url.pathname += '/';
                window.history.replaceState(window.history.state, '', url.href);
            }
        }
        // Move the existing control with its provider, keyboard handling and popup.
        if (mounted.widget?.isConnected) return;
        const widget = header.querySelector('.pc-desktop-navigation__buttons ' + widgetSelector)
            || header.querySelector(widgetSelector);
        const input = widget?.querySelector('input');
        if (!input) return;

        const {initial} = mounted;
        const focused = document.activeElement === initial;
        mounted.origin = widget.parentElement;
        mounted.widget = widget;
        mounted.placeholder = input.placeholder;
        input.placeholder = initial.placeholder;
        slot.replaceChildren(widget);
        if (focused || initial.value) transferInput(initial, input, focused);
    }

    function start() {
        // Suggest sets this body class asynchronously to expand a header search.
        // Leave the widget's own focus state and keyboard handling intact.
        new MutationObserver(() => {
            if (mounted?.slot.contains(document.activeElement) &&
                    document.body.classList.contains('dc-root_focused-search')) {
                document.body.classList.remove('dc-root_focused-search');
            }
        }).observe(document.body, {attributes: true, attributeFilter: ['class']});

        // update() is idempotent once the widget and controls are mounted.
        // Never skip focus or a Viewer remount for the rest of the frame.
        new MutationObserver(update).observe(document.documentElement, {childList: true, subtree: true});
        update();
    }

    // Let the Viewer attach its event handlers to the server-rendered markup first.
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', () => requestAnimationFrame(start), {once: true});
    } else {
        requestAnimationFrame(start);
    }
})();
