(() => {
    'use strict';

    const installation = Symbol.for('ytsaurus.landing.search');
    if (window[installation]) return;
    window[installation] = true;

    const widgetSelector = '.dc-search-suggest__wrapper';
    let mounted;
    // update() moves nodes the header's own MutationObserver also watches.
    // Without this guard each move re-triggers update(), which read as the
    // controls blinking rather than just swapping the search field once.
    let ignoreOwnMutations = false;

    // Viewer can remove or re-render its controls while search is active,
    // repeatedly and on its own schedule, not just once on focus/blur. Prior
    // code tried to mirror that live (create the fallback, remove it, create
    // it again...), which blinked in sync with whatever Viewer was doing.
    // Instead, clone the controls once, leave the clone mounted permanently,
    // and let CSS alone (:focus-within) pick which of the two is visible -
    // nothing here reacts to Viewer's own churn anymore.
    function ensureFallback(state) {
        if (state.fallback?.isConnected) return;
        const {header, slot} = state;
        const actions = header.querySelector('.pc-desktop-navigation__buttons');
        if (!actions) return;
        const selector = '.pc-desktop-navigation__buttons :is(.dc-controls, .Controls) button[aria-label]';
        const buttons = actions.querySelectorAll(selector);
        if (buttons.length < 2) return;

        const group = document.createElement('li');
        group.className = 'yt-landing-controls';
        for (const original of buttons) {
            const label = original.getAttribute('aria-label');
            const button = original.cloneNode(true);
            button.removeAttribute('id');
            button.removeAttribute('aria-describedby');
            button.addEventListener('mousedown', (event) => event.preventDefault());
            button.addEventListener('click', () => {
                // Resolve the matching real button at click time: Viewer may
                // have replaced it since the clone was made.
                const live = Array.from(actions.querySelectorAll(selector)).find(
                    (item) => item.getAttribute('aria-label') === label
                );
                slot.querySelector('input')?.blur();
                live?.focus({preventScroll: true});
                live?.click();
            });
            group.append(button);
        }
        state.fallback = group;
        actions.append(group);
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

    // The page ships an editable input before the Viewer provider is ready.
    // Only that input needs a submit handler. The Viewer handles its own Enter.
    document.addEventListener('keydown', (event) => {
        const input = event.target;
        if (!input.matches?.('.yt-landing-search > input')) return;
        if (event.key !== 'Enter' || event.isComposing || event.repeat) return;
        event.preventDefault();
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
    });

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
      ignoreOwnMutations = true;
      try {
        const slot = document.querySelector('.yt-landing-search');
        const header = document.querySelector('.pc-desktop-navigation__right');
        const english = document.documentElement.lang.startsWith('en');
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
            mounted.controlObserver.disconnect();
            mounted.fallback?.remove();
            mounted = null;
        }
        if (!slot || !header) return;
        if (!mounted) {
            const initial = slot.querySelector('input');
            if (!initial) return;
            const controlObserver = new MutationObserver(() => {
                if (ignoreOwnMutations) return;
                if (mounted?.header === header) ensureFallback(mounted);
            });
            controlObserver.observe(header, {subtree: true, attributes: true, attributeFilter: ['class', 'hidden', 'style']});
            mounted = {slot, header, english, initial, controlObserver};
            // The native language switch replaces /ru/ or /en/ in the URL.
            // Header links can omit the last slash, including in PR previews.
            const url = new URL(window.location.href);
            if (/\/(ru|en)$/.test(url.pathname)) {
                url.pathname += '/';
                window.history.replaceState(window.history.state, '', url.href);
            }
        }
        ensureFallback(mounted);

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
      } finally {
        requestAnimationFrame(() => { ignoreOwnMutations = false; });
      }
    }

    function start() {
        // Suggest sets this body class asynchronously to expand a header search.
        // Leave the widget's own focus state and keyboard handling intact.
        new MutationObserver(() => {
            if (ignoreOwnMutations) return;
            if (mounted?.slot.isConnected && mounted.widget?.contains(document.activeElement) &&
                    document.body.classList.contains('dc-root_focused-search')) {
                document.body.classList.remove('dc-root_focused-search');
                ensureFallback(mounted);
            }
        }).observe(document.body, {attributes: true, attributeFilter: ['class']});
        new MutationObserver(() => {
            if (ignoreOwnMutations) return;
            update();
        }).observe(document.documentElement, {childList: true, subtree: true});
        update();
    }

    // Let the Viewer attach its event handlers to the server-rendered markup first.
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', () => requestAnimationFrame(start), {once: true});
    } else {
        requestAnimationFrame(start);
    }
})();
