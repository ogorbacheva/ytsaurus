(() => {
    'use strict';

    const installed = Symbol.for('ytsaurus.landing.platformMap');
    if (window[installed] || !HTMLElement.prototype.showPopover || !window.ResizeObserver) return;
    window[installed] = true;
    /* @gravity-ui/icons 2.23.0 · https://github.com/gravity-ui/icons
     * The MIT License (MIT)
     *
     * Copyright (c) 2022 YANDEX LLC
     *
     * Permission is hereby granted, free of charge, to any person obtaining a copy
     * of this software and associated documentation files (the "Software"), to deal
     * in the Software without restriction, including without limitation the rights
     * to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
     * copies of the Software, and to permit persons to whom the Software is
     * furnished to do so, subject to the following conditions:
     *
     * The above copyright notice and this permission notice shall be included in
     * all copies or substantial portions of the Software.
     *
     * THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
     * IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
     * FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
     * AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
     * LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
     * OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN
     * THE SOFTWARE.
     */
    const icons = {
        ui: ['layout-header-side-content', '<path fill="currentColor" fill-rule="evenodd" d="M12 3.5H4A1.5 1.5 0 0 0 2.5 5v.5h11V5A1.5 1.5 0 0 0 12 3.5M2.5 11V7h2v5.5H4A1.5 1.5 0 0 1 2.5 11M6 12.5h6a1.5 1.5 0 0 0 1.5-1.5V7H6zM4 2a3 3 0 0 0-3 3v6a3 3 0 0 0 3 3h8a3 3 0 0 0 3-3V5a3 3 0 0 0-3-3z" clip-rule="evenodd"/>'],
        cli: ['terminal-line', '<path fill="currentColor" fill-rule="evenodd" d="M1.22 11.22a.75.75 0 1 0 1.06 1.06l3.75-3.75a.75.75 0 0 0 0-1.06L2.28 3.72a.75.75 0 0 0-1.06 1.06L4.44 8zm13.03 1.28a.75.75 0 0 0 0-1.5h-6.5a.75.75 0 0 0 0 1.5z" clip-rule="evenodd"/>'],
        sdk: ['code', '<path fill="currentColor" fill-rule="evenodd" d="M10.218 3.216a.75.75 0 0 0-1.436-.431l-3 10a.75.75 0 0 0 1.436.43zM4.53 4.97a.75.75 0 0 1 0 1.06L2.56 8l1.97 1.97a.75.75 0 0 1-1.06 1.06l-2.5-2.5a.75.75 0 0 1 0-1.06l2.5-2.5a.75.75 0 0 1 1.06 0m6.94 6.06a.75.75 0 0 1 0-1.06L13.44 8l-1.97-1.97a.75.75 0 0 1 1.06-1.06l2.5 2.5a.75.75 0 0 1 0 1.06l-2.5 2.5a.75.75 0 0 1-1.06 0" clip-rule="evenodd"/>'],
        yql: ['database-magnifier', '<g fill="currentColor" fill-rule="evenodd" clip-rule="evenodd"><path d="M11.25 8.249a3 3 0 0 1 3 3c0 .556-.154 1.075-.418 1.521l1.448 1.448a.75.75 0 0 1-1.06 1.061l-1.449-1.448a3 3 0 0 1-1.521.418 3 3 0 0 1 0-6m0 1.5a1.5 1.5 0 1 0 0 3 1.5 1.5 0 0 0 0-3"/><path d="M6.5.502c3.314 0 6 1 6 3v2.75a.75.75 0 0 1-1.5 0v-.63c-1.1.586-2.708.88-4.5.88s-3.4-.294-4.5-.88v1.63c0 .18.078.517.885.888.772.356 1.945.587 3.378.61a.75.75 0 0 1-.025 1.5c-1.55-.024-2.95-.273-3.98-.747A5 5 0 0 1 2 9.373v1.88c0 .18.078.516.885.887.772.356 1.945.587 3.378.61a.75.75 0 0 1-.025 1.5c-1.55-.024-2.95-.273-3.98-.747C1.166 13 .5 12.247.5 11.253v-8a.8.8 0 0 1 .059-.292q.014-.029.029-.055C1.072 1.303 3.534.502 6.5.502m0 1.5c-1.538 0-2.799.236-3.615.612-.814.375-.885.713-.885.888 0 .174.071.513.885.887.816.376 2.077.613 3.615.613s2.799-.237 3.615-.613c.814-.374.885-.713.885-.887s-.071-.513-.885-.888C9.3 2.238 8.038 2.002 6.5 2.002"/></g>'],
        mr: ['branches-right-arrow-right', '<path fill="currentColor" fill-rule="evenodd" d="M12 2.75a.75.75 0 1 0 1.5 0 .75.75 0 0 0-1.5 0M12.75.5A2.25 2.25 0 0 0 10.628 2h-.378a3 3 0 0 0-3 3v2.19L5.03 4.97a.75.75 0 0 0-1.06 1.06l1.22 1.22H1.75a.75.75 0 0 0 0 1.5h3.44L3.97 9.97a.75.75 0 1 0 1.06 1.06l2.22-2.22V11a3 3 0 0 0 3 3h.378a2.251 2.251 0 1 0 0-1.5h-.378a1.5 1.5 0 0 1-1.5-1.5V8.75h1.878a2.251 2.251 0 1 0 0-1.5H8.75V5a1.5 1.5 0 0 1 1.5-1.5h.378a2.251 2.251 0 1 0 2.122-3M12 13.25a.75.75 0 1 0 1.5 0 .75.75 0 0 0-1.5 0m.75-4.5a.75.75 0 1 1 0-1.5.75.75 0 0 1 0 1.5" clip-rule="evenodd"/>'],
        ch: ['chart-column', '<g clip-path="url(#a)"><path fill="currentColor" fill-rule="evenodd" d="M11.5 3.5h2a.5.5 0 0 1 .5.5v8a.5.5 0 0 1-.5.5h-2a.5.5 0 0 1-.5-.5V4a.5.5 0 0 1 .5-.5m-2.5 9a.5.5 0 0 0 .5-.5V7a.5.5 0 0 0-.5-.5H7a.5.5 0 0 0-.5.5v5a.5.5 0 0 0 .5.5zm-4.5 0A.5.5 0 0 0 5 12v-2a.5.5 0 0 0-.5-.5h-2a.5.5 0 0 0-.5.5v2a.5.5 0 0 0 .5.5zm-1 1.5h-1a2 2 0 0 1-2-2v-2a2 2 0 0 1 2-2h2q.26 0 .5.063V7a2 2 0 0 1 2-2h2q.26 0 .5.063V4a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2z" clip-rule="evenodd"/></g><defs><clipPath id="a"><path fill="currentColor" d="M0 0h16v16H0z"/></clipPath></defs>'],
        sp: ['sparkles', '<path fill="currentColor" d="M13 10a.75.75 0 0 1 .725.556 2.37 2.37 0 0 0 1.72 1.72.75.75 0 0 1 0 1.449 2.37 2.37 0 0 0-1.72 1.72.75.75 0 0 1-1.45 0 2.37 2.37 0 0 0-1.72-1.72.75.75 0 0 1 0-1.45 2.37 2.37 0 0 0 1.72-1.72l.043-.117A.75.75 0 0 1 13 10M7 0a1.5 1.5 0 0 1 1.48 1.253c.242 1.455.696 2.364 1.3 2.968.603.603 1.512 1.057 2.967 1.3a1.5 1.5 0 0 1 0 2.958c-1.455.243-2.364.697-2.968 1.3-.603.604-1.057 1.513-1.3 2.968a1.5 1.5 0 0 1-2.958 0c-.243-1.455-.697-2.364-1.3-2.968-.604-.603-1.513-1.057-2.968-1.3a1.5 1.5 0 0 1 0-2.958c1.455-.243 2.364-.697 2.968-1.3.603-.604 1.057-1.513 1.3-2.968l.028-.133A1.5 1.5 0 0 1 7 0m0 1.5C6.45 4.8 4.8 6.45 1.5 7c3.3.55 4.95 2.2 5.5 5.5.55-3.3 2.2-4.95 5.5-5.5C9.2 6.45 7.55 4.8 7 1.5"/>'],
        flow: ['pulse', '<g clip-path="url(#a)"><path fill="currentColor" fill-rule="evenodd" d="M9.235 1a.75.75 0 0 1 .74.56l2.034 7.726 1.09-1.908A.75.75 0 0 1 13.75 7h1.5a.75.75 0 0 1 0 1.5h-1.065l-1.784 3.122a.75.75 0 0 1-1.376-.181l-1.71-6.496-2.083 9.466a.75.75 0 0 1-1.446.07L3.544 7.55l-.65 1.085A.75.75 0 0 1 2.25 9H.75a.75.75 0 1 1 0-1.5h1.075l1.282-2.136a.75.75 0 0 1 1.357.155l1.898 5.868 2.156-9.798A.75.75 0 0 1 9.235 1" clip-rule="evenodd"/></g><defs><clipPath id="a"><path fill="currentColor" d="M0 0h16v16H0z"/></clipPath></defs>'],
        flyt: ['shuffle', '<path fill="currentColor" fill-rule="evenodd" d="M1.75 12.5a.75.75 0 0 1 0-1.5h2.044c.86 0 1.644-.49 2.021-1.262L6.665 8l-.85-1.738A2.25 2.25 0 0 0 3.794 5H1.75a.75.75 0 1 1 0-1.5h2.044a3.75 3.75 0 0 1 3.369 2.103l.337.69.337-.69A3.75 3.75 0 0 1 11.206 3.5h1.233l-.97-.97a.75.75 0 0 1 1.061-1.06l2.25 2.25a.75.75 0 0 1 0 1.06l-2.25 2.25a.75.75 0 1 1-1.06-1.06l.97-.97h-1.234c-.86 0-1.644.49-2.021 1.262l-2.022 4.135A3.75 3.75 0 0 1 3.794 12.5zm6.639-1.542.696-1.424.1.204A2.25 2.25 0 0 0 11.206 11h1.233l-.97-.97a.75.75 0 1 1 1.061-1.06l2.25 2.25a.75.75 0 0 1 0 1.06l-2.25 2.25a.75.75 0 1 1-1.06-1.06l.97-.97h-1.234a3.75 3.75 0 0 1-2.905-1.378q.046-.08.088-.164" clip-rule="evenodd"/>'],
        sch: ['bars-play', '<path fill="currentColor" fill-rule="evenodd" d="M1.75 3.25a.75.75 0 0 1 .75-.75h11a.75.75 0 0 1 0 1.5h-11a.75.75 0 0 1-.75-.75m.75 3a.75.75 0 0 0 0 1.5h11a.75.75 0 0 0 0-1.5zm0 3.75a.75.75 0 0 0 0 1.5h4.25a.75.75 0 0 0 0-1.5zm11 3.116a1 1 0 0 0 0-1.732l-3-1.732a1 1 0 0 0-1.5.866v3.464a1 1 0 0 0 1.5.866z" clip-rule="evenodd"/>'],
        stat: ['layout-cells', '<path fill="currentColor" fill-rule="evenodd" d="M9.25 3.5h-2.5v2h2.5zM4 3.5h1.25v2H2.5V5A1.5 1.5 0 0 1 4 3.5M2.5 7h2.75v2H2.5zm0 3.5v.5A1.5 1.5 0 0 0 4 12.5h1.25v-2zm4.25 0v2h2.5v-2zm4 0v2H12a1.5 1.5 0 0 0 1.5-1.5v-.5zM13.5 9h-2.75V7h2.75zM9.25 9h-2.5V7h2.5zm1.5-5.5v2h2.75V5A1.5 1.5 0 0 0 12 3.5zM4 2a3 3 0 0 0-3 3v6a3 3 0 0 0 3 3h8a3 3 0 0 0 3-3V5a3 3 0 0 0-3-3z" clip-rule="evenodd"/>'],
        dyn: ['arrows-rotate-right', '<path fill="currentColor" fill-rule="evenodd" d="M8 1.5a6.5 6.5 0 0 0-6.445 5.649.75.75 0 1 0 1.488.194A5.001 5.001 0 0 1 11.57 4.5h-1.32a.75.75 0 0 0 0 1.5h3a.75.75 0 0 0 .75-.75v-3a.75.75 0 0 0-1.5 0v1.06A6.48 6.48 0 0 0 8 1.5m-5.25 13a.75.75 0 0 1-.75-.75v-3a.75.75 0 0 1 .75-.75h3a.75.75 0 0 1 0 1.5H4.43a5.001 5.001 0 0 0 8.528-2.843.75.75 0 1 1 1.487.194A6.501 6.501 0 0 1 3.5 12.691v1.059a.75.75 0 0 1-.75.75" clip-rule="evenodd"/>'],
        q: ['layout-split-columns-3', '<g clip-path="url(#a)"><path fill="currentColor" fill-rule="evenodd" d="M2.5 12.5H3a.5.5 0 0 0 .5-.5V4a.5.5 0 0 0-.5-.5h-.5A.5.5 0 0 0 2 4v8a.5.5 0 0 0 .5.5M3 14h-.5a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2H3a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2m4.75-1.5h.5a.5.5 0 0 0 .5-.5V4a.5.5 0 0 0-.5-.5h-.5a.5.5 0 0 0-.5.5v8a.5.5 0 0 0 .5.5m.5 1.5h-.5a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h.5a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2m5.25-1.5H13a.5.5 0 0 1-.5-.5V4a.5.5 0 0 1 .5-.5h.5a.5.5 0 0 1 .5.5v8a.5.5 0 0 1-.5.5M13 14h.5a2 2 0 0 0 2-2V4a2 2 0 0 0-2-2H13a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2" clip-rule="evenodd"/></g><defs><clipPath id="a"><path fill="currentColor" d="M0 0h16v16H0z"/></clipPath></defs>'],
        cyp: ['database', '<path fill="currentColor" fill-rule="evenodd" d="M11.615 4.888c.814-.375.885-.714.885-.888s-.071-.513-.885-.888S9.538 2.5 8 2.5s-2.799.237-3.615.612C3.57 3.487 3.5 3.826 3.5 4s.071.513.885.888S6.462 5.5 8 5.5s2.799-.237 3.615-.612m.885 1.235C11.4 6.708 9.792 7 8 7s-3.4-.292-4.5-.877V8c0 .174.071.513.885.888S6.462 9.5 8 9.5s2.799-.237 3.615-.612c.814-.375.885-.714.885-.888zm0 4C11.4 10.708 9.792 11 8 11s-3.4-.293-4.5-.877V12c0 .174.071.513.885.887.816.377 2.077.613 3.615.613s2.799-.236 3.615-.613c.814-.374.885-.713.885-.887zM14 4c0-2-2.686-3-6-3S2 2 2 4v8c0 2 2.686 3 6 3s6-1 6-3z" clip-rule="evenodd"/>'],
        arrow: ['arrow-up-right', '<path fill="currentColor" d="M12.728 2.521a.75.75 0 0 1 .75.75v5.657a.751.751 0 0 1-1.5 0V5.083l-8.176 8.176a.75.75 0 0 1-1.061-1.06l8.176-8.177H7.07a.75.75 0 0 1 .001-1.5z"/>'],
        go: ['chevron-right', '<path fill="currentColor" fill-rule="evenodd" d="M5.47 13.03a.75.75 0 0 1 0-1.06L9.44 8 5.47 4.03a.75.75 0 0 1 1.06-1.06l4.5 4.5a.75.75 0 0 1 0 1.06l-4.5 4.5a.75.75 0 0 1-1.06 0" clip-rule="evenodd"/>'],
        close: ['xmark', '<path fill="currentColor" fill-rule="evenodd" d="M3.47 3.47a.75.75 0 0 1 1.06 0L8 6.94l3.47-3.47a.75.75 0 1 1 1.06 1.06L9.06 8l3.47 3.47a.75.75 0 1 1-1.06 1.06L8 9.06l-3.47 3.47a.75.75 0 0 1-1.06-1.06L6.94 8 3.47 4.53a.75.75 0 0 1 0-1.06" clip-rule="evenodd"/>'],
    };
    // A tile and its popover can show the same icon at the same time.
    let iconId = 0;
    function pic(key) {
        const [name, content] = icons[key];
        const id = 'wm-clip-' + ++iconId;
        const paths = content.replaceAll('id="a"', 'id="' + id + '"').replaceAll('url(#a)', 'url(#' + id + ')');
        return `<svg class="pic" data-gravity-icon="${name}" aria-hidden="true" width="16" height="16" viewBox="0 0 16 16" fill="none">${paths}</svg>`;
    }
    const access = ['ui', 'cli', 'sdk'],
        compute = ['yql', 'mr', 'ch', 'sp', 'flow', 'flyt'],
        storage = ['stat', 'dyn', 'q', 'cyp'];

    let en, board, stage, dialog, info, frame;
    const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
    const t = (ru, eng) => (en ? eng : ru);
    const el = (s, root = document) => root.querySelector(s);
    const attr = (key, label) =>
        '<button type="button" class="wm-round" data-act="' +
        key +
        '" title="' +
        label +
        '" aria-label="' +
        label +
        '">' +
        (icons[key] ? pic(key) : '') +
        '</button>';
    const logo = (key) => '<span class="wm-icon">' + pic(key) + '</span>';
    const newLink = (a, icon) => {
        const out = a.cloneNode(true);
        out.href = a.href;
        out.target = '_blank';
        out.rel = 'noopener';
        const label = a.textContent.trim(),
            split = label.lastIndexOf(' ') + 1;
        const tail = document.createElement('span');
        tail.className = 'wm-link-end';
        tail.textContent = label.slice(split);
        tail.insertAdjacentHTML('beforeend', pic(icon));
        out.replaceChildren(label.slice(0, split), tail);
        return out;
    };

    function tile(k) {
        const kind = access.includes(k)
            ? 'access'
            : compute.includes(k)
              ? 'compute'
              : k === 'sch'
                ? 'resource'
                : 'storage';

        const button = document.createElement('button');
        button.type = 'button';
        button.className = 'wm-tile ' + kind;
        button.dataset.key = k;
        button.setAttribute('aria-haspopup', 'dialog');
        button.setAttribute('aria-controls', 'wm-card');
        button.setAttribute('aria-expanded', 'false');
        button.innerHTML = (kind === 'compute' ? '' : logo(k)) + '<b></b>';
        el('b', button).textContent = info[k].name;
        return button;
    }
    function group(i, label, keys, foundation) {
        const node = document.createElement('div');
        node.className = 'wm-group g' + i;
        node.setAttribute('role', 'group');
        node.setAttribute('aria-label', label);
        node.innerHTML =
            '<div class="wm-frame"><div class="wm-label"></div><div class="wm-items"></div></div>';
        el('.wm-label', node).textContent = label;
        el('.wm-items', node).append(...keys.map(tile));
        if (foundation) {
            node.insertAdjacentHTML('beforeend', '<div class="wm-brace"><i></i></div>');
            node.append(tile(foundation));
        }
        return node;
    }
    function draw() {
        const paper = el('.wm-wires', stage),
            view = paper.getBoundingClientRect();
        if (!view.width) return;
        const box = (n) => {
            const r = n.getBoundingClientRect();
            return {
                l: r.left - view.left,
                r: r.right - view.left,
                t: r.top - view.top,
                b: r.bottom - view.top,
                x: r.left - view.left + r.width / 2,
                y: r.top - view.top + r.height / 2,
            };
        };
        const get = (k) => el('[data-key="' + k + '"]', stage);
        const path = [],
            narrow = board.getBoundingClientRect().width < 850;
        function wire(a, b, x, y, u, v, vertical = false, bend = 0) {
            const mid = (x + u) / 2,
                my = (y + v) / 2;
            const curve = bend
                ? `Q${mid} ${my + 2 * bend}`
                : vertical
                  ? `C${x} ${my} ${u} ${my}`
                  : `C${mid} ${y} ${mid} ${v}`;
            const d = `M${x} ${y} ${curve} ${u} ${v}`;
            const delay = -((path.length * 0.637) % 4);
            path.push(
                '<g data-a="' +
                    a +
                    '" data-b="' +
                    b +
                    '"><path d="' +
                    d +
                    '"/><path d="' +
                    d +
                    '" pathLength="100" style="animation-delay:' +
                    delay +
                    's"/></g>'
            );
        }
        const frame = (i) => box(el('.g' + i + ' .wm-frame', stage));
        const bar = frame(0);
        const engines = frame(1);
        const data = frame(2);
        // Both access paths share the midpoint of the frame.
        wire('group0', 'group1', bar.x, bar.b, engines.x, engines.t, true);
        wire('group0', 'group2', bar.x, bar.b, data.x, data.t, true);
        if (narrow) {
            const bend = Math.min(6, (data.l - engines.r) * 0.13);
            wire('group1', 'group2', engines.r, engines.y, data.l, data.y, false, -bend);
        } else {
            const sources = compute.filter((_, i) => i % 2 === 1);
            for (const [j, b] of storage.slice(0, 3).entries()) {
                const q = box(get(b));
                const end = q.l - 15;
                for (const [i, a] of sources.entries()) {
                    const p = box(get(a));
                    const start = p.r + 15;
                    const bend = i === j ? Math.min(9, (end - start) * 0.12) * (i === 2 ? 1 : -1) : 0;
                    wire(a, b, start, p.y + (j - 1) * 8, end, q.y + (i - 1) * 8, false, bend);
                }
            }
        }
        // A YQL query can run as a sequence of MapReduce operations.
        const yql = box(get('yql'));
        const mr = box(get('mr'));
        if (mr.t >= yql.b) {
            wire('yql', 'mr', yql.x, yql.b, mr.x, mr.t, true);
        } else {
            wire('yql', 'mr', yql.r, yql.y, mr.l, mr.y, false, -2);
        }
        paper.innerHTML = path.join('');
        placeCard();
        highlight(stage.querySelector('.wm-tile:is(:hover,:focus-visible)'));
    }
    function highlight(n) {
        // Keep the flow visible without highlighting other components.
        const key = n?.dataset.key;
        const k = ['cyp', 'yql', 'mr'].includes(key) ? null : key;
        stage.dataset.focus = k || '';
        for (const p of stage.querySelectorAll('.wm-wires g')) {
            const { a, b } = p.dataset;
            const group = access.includes(k) ? 'group0' : storage.includes(k) ? 'group2' : 'group1';
            const row = 2 * Math.floor(compute.indexOf(k) / 2);
            const lit =
                a === group ||
                b === group ||
                a === k ||
                b === k ||
                (row >= 0 && (a === compute[row + 1] || b === compute[row])) ||
                (k === 'sch' && (compute.includes(a) || compute.includes(b)));
            p.classList.toggle('lit', !!k && lit);
        }
    }
    let anchor = null;
    let hoverTimer;
    let hovering = false;

    function cancelHover() {
        clearTimeout(hoverTimer);
    }

    function leaveHover() {
        cancelHover();
        if (hovering && !dialog.contains(document.activeElement)) {
            // Allow the pointer to cross the gap between a tile and the popover.
            hoverTimer = setTimeout(() => hideCard(), 240);
        }
    }

    function bindHover() {
        stage.onpointerover = (e) => {
            const node = e.target.closest('.wm-tile');
            highlight(node);
            if (!node || e.pointerType !== 'mouse' || node.contains(e.relatedTarget)) return;
            if (anchor && !hovering) return;
            cancelHover();
            if (node !== anchor) {
                hoverTimer = setTimeout(() => {
                    if (node.isConnected && node.matches(':hover')) showCard(node, false, true);
                }, 160);
            }
        };
        stage.onpointerout = (e) => {
            const node = e.target.closest('.wm-tile');
            if (node && e.pointerType === 'mouse' && !node.contains(e.relatedTarget)) leaveHover();
        };
        dialog.onpointerenter = cancelHover;
        dialog.onpointerleave = leaveHover;
        dialog.onfocusin = cancelHover;
        stage.onfocusin = (e) => highlight(e.target.closest('.wm-tile'));
        stage.onpointerleave = stage.onfocusout = () => highlight(null);
    }

    function hideCard(focus = false) {
        cancelHover();
        hovering = false;
        if (!anchor) return;
        const previous = anchor;
        anchor = null;
        previous.setAttribute('aria-expanded', 'false');
        if (dialog.matches(':popover-open')) dialog.hidePopover();
        dialog.hidden = true;
        if (focus) previous.focus({ preventScroll: true });
    }
    function placeCard() {
        if (!anchor) return;
        const r = anchor.getBoundingClientRect(),
            gap = 12,
            edge = 10;
        const vw = Math.min(document.documentElement.clientWidth, document.body.clientWidth),
            vh = window.innerHeight;
        const header = el('.pc-navigation'),
            top = Math.max(edge, Math.min(86, (header?.getBoundingClientRect().bottom || 0) + edge));
        if (r.bottom < top - edge || r.top > vh || !anchor.isConnected) {
            hideCard();
            return;
        }
        dialog.style.maxWidth = vw - 2 * edge + 'px';
        const w = dialog.offsetWidth;
        const right = vw - edge - r.right - gap,
            left = r.left - gap - edge;
        const side = Math.max(left, right) >= w;
        const above = r.top - top - gap,
            below = vh - edge - r.bottom - gap;
        const available = side ? vh - top - edge : Math.max(above, below, 120);
        dialog.style.maxHeight = Math.min(available, vh * 0.62) + 'px';
        const h = dialog.offsetHeight;
        let x = vw < 600 ? (vw - w) / 2 : (r.left + r.right - w) / 2,
            y = below >= h || below >= above ? r.bottom + gap : r.top - gap - h;
        if (side) {
            x = right >= left ? r.right + gap : r.left - gap - w;
            y = (r.top + r.bottom - h) / 2;
        }
        dialog.style.left = Math.max(edge, Math.min(vw - edge - w, x)) + 'px';
        dialog.style.top = Math.max(top, Math.min(vh - edge - h, y)) + 'px';
    }
    function showCard(node, keyboard, hover = false) {
        if (node === anchor) {
            if (keyboard && hovering) {
                cancelHover();
                hovering = false;
                el('button', dialog).focus({ preventScroll: true });
                return;
            }
            hideCard();
            return;
        }
        hideCard();
        const k = node.dataset.key,
            d = info[k];
        anchor = node;
        hovering = hover;
        node.setAttribute('aria-expanded', 'true');
        dialog.innerHTML =
            '<div class="wm-panel"><div class="wm-title-row">' +
            logo(k) +
            '<h3 id="wm-title"></h3>' +
            attr('close', t('Закрыть', 'Close')) +
            '</div><p></p><div class="wm-example"><b>' +
            t('Пример использования', 'Usage example') +
            '</b><span></span></div></div>';
        el('h3', dialog).textContent = d.name;
        el('p', dialog).textContent = d.text;
        el('.wm-example span', dialog).textContent = d.sample;
        if (d.href) {
            const link = document.createElement('a');
            link.href = d.href;
            link.target = '_blank';
            link.rel = 'noopener';
            link.innerHTML = t('К документации', 'Read the docs') + pic('go');
            el('.wm-panel', dialog).append(link);
        }
        dialog.hidden = false;
        dialog.showPopover();
        placeCard();
        dialog.scrollTop = 0;
        if (keyboard) el('button', dialog).focus({ preventScroll: true });
        if (!reducedMotion.matches)
            dialog.animate(
                [
                    { opacity: 0, transform: 'translateY(4px)' },
                    { opacity: 1, transform: 'none' },
                ],
                { duration: 140 }
            );
    }
    document.addEventListener('pointerdown', (e) => {
        if (anchor && !dialog.contains(e.target) && !anchor.contains(e.target)) hideCard();
    });
    document.addEventListener('focusin', (e) => {
        if (anchor && !dialog.contains(e.target) && !anchor.contains(e.target)) hideCard();
    });
    window.addEventListener('scroll', placeCard, { passive: true });
    window.addEventListener('resize', placeCard);

    const obs = new ResizeObserver(() => {
        cancelAnimationFrame(frame);
        frame = requestAnimationFrame(() => {
            if (board?.isConnected) draw();
        });
    });
    function mount() {
        const original = el('.yt-landing-platform .pc-content__text .yfm'),
            quick = el('.yt-landing-quickstart .pc-content__text .yfm');
        if (!original || !quick || board?.isConnected) return;
        const src = [...original.querySelectorAll('li')];
        const wrap = original.closest('.yt-landing-intro .pc-card-layout-block__content');
        if (!wrap) return;

        const keys = [...access, ...compute, 'sch', ...storage];
        const lists = [...original.querySelectorAll('ul')];
        const options = [...quick.querySelectorAll('p')];
        const links = [...original.querySelectorAll('p a')];
        // Leave the original YFM cards visible if their structure has changed.
        if (
            src.length !== keys.length ||
            lists.length !== 3 ||
            links.length !== 3 ||
            lists.some((list) => !list.previousElementSibling) ||
            !options.length ||
            options.some((p) => !el('strong a', p) || p.querySelectorAll('a').length !== 1) ||
            src.some((li) => !el('a,strong', li) || !el('em', li))
        )
            return;
        en = (location.pathname.match(/\/(ru|en)(?:\/|$)/)?.[1] || document.documentElement.lang) === 'en';
        const labels = lists.map((list) => list.previousElementSibling.textContent.trim());
        info = {};
        src.forEach((li, i) => {
            const title = el('a,strong', li),
                em = el('em', li),
                copy = li.cloneNode(true);
            copy.querySelectorAll('a,strong,em').forEach((n) => n.remove());
            info[keys[i]] = {
                name: title.textContent.trim(),
                text: copy.textContent.trim(),
                sample: em?.textContent || '',
                href: title.href,
            };
        });
        board = document.createElement('section');
        board.className = 'wm-board';

        board.innerHTML =
            '<div class="wm-head"><h2></h2></div>' +
            '<div class="wm-map"><div class="wm-stage"><svg class="wm-wires" aria-hidden="true"></svg></div><div class="wm-links"></div></div>' +
            '<h2 class="wm-start-title"></h2><div class="wm-quick"></div><aside id="wm-card" role="dialog" class="wm-dialog" aria-labelledby="wm-title" popover="manual" hidden></aside>';
        el('.wm-head h2', board).textContent =
            el('.yt-landing-platform .pc-title-item', wrap)?.textContent.trim() ||
            t('Как устроена платформа', 'How the platform works');
        el('.wm-start-title', board).textContent =
            el('.yt-landing-quickstart .pc-title-item', wrap)?.textContent.trim() ||
            t('С чего начать', 'Where to start');
        el('.wm-links', board).append(...links.map((a) => newLink(a, 'arrow')));
        for (const p of options) {
            const link = el('strong a', p);
            const card = link.cloneNode(false);
            card.className = 'wm-option';
            const heading = document.createElement('h3');
            heading.textContent = link.textContent;
            const description = p.cloneNode(true);
            el('strong', description).remove();
            el('br', description)?.remove();
            card.append(heading);
            card.insertAdjacentHTML('beforeend', pic('arrow'));
            card.append(description);
            el('.wm-quick', board).append(card);
        }
        stage = el('.wm-stage', board);
        dialog = el('#wm-card', board);

        stage.append(
            group(0, labels[0], access),
            group(1, labels[1], compute, 'sch'),
            group(2, labels[2], storage.slice(0, 3), 'cyp')
        );
        dialog.onclick = (e) => {
            if (e.target.closest('[data-act=close]')) hideCard(true);
        };
        board.onclick = (e) => {
            const n = e.target.closest('button');
            if (!n) return;

            if (n.dataset.key && (!e.detail || e.pointerType !== 'mouse')) showCard(n, !e.detail);
        };
        bindHover();

        wrap.prepend(board);
        wrap.classList.add('wm-ready');
        obs.disconnect();
        obs.observe(stage);
        for (const n of stage.querySelectorAll('.wm-group,.wm-tile')) obs.observe(n);
        draw();
    }
    window.addEventListener('keydown', (e) => {
        if (e.key === 'Escape') cancelHover();
        if (anchor && e.key === 'Escape') {
            e.preventDefault();
            hideCard(!hovering || dialog.contains(document.activeElement));
            return;
        }
    });
    new MutationObserver(() => {
        if (board?.isConnected) return;
        if (board) {
            hideCard();
            obs.disconnect();
            board = null;
        }
        mount();
    }).observe(document.documentElement, { childList: true, subtree: true });
    mount();
})();
