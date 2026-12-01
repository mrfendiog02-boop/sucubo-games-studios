/* SUCUBO GAMES STUDIOS · motor mínimo de plantillas para el sitio estático */
(function () {
  'use strict';

  class DCLogic {
    constructor(props) {
      this.props = props || {};
      this.state = {};
    }
    setState(patch) {
      const next = typeof patch === 'function' ? patch(this.state) : patch;
      Object.assign(this.state, next);
      if (this.__render) this.__render();
    }
  }
  window.DCLogic = DCLogic;

  const HOLE = /\{\{\s*([^}]+?)\s*\}\}/g;

  function lookup(scope, expr) {
    expr = expr.trim();
    if (expr === 'true') return true;
    if (expr === 'false') return false;
    if (expr === 'null') return null;
    if (/^-?\d+(\.\d+)?$/.test(expr)) return Number(expr);
    let cur = scope;
    for (const part of expr.split('.')) {
      if (cur == null) return undefined;
      cur = cur[part];
    }
    return cur;
  }

  function fillText(str, scope) {
    return str.replace(HOLE, (_, e) => {
      const v = lookup(scope, e);
      return v == null || v === false ? '' : String(v);
    });
  }

  function soleHole(str) {
    const m = str.match(/^\s*\{\{\s*([^}]+?)\s*\}\}\s*$/);
    return m ? m[1] : null;
  }

  const BOOL_ATTRS = new Set(['disabled', 'checked', 'selected', 'hidden', 'required', 'readonly', 'open', 'muted', 'autoplay', 'loop', 'playsinline']);

  function build(node, scope, out) {
    if (node.nodeType === 3) {
      out.push(document.createTextNode(fillText(node.nodeValue, scope)));
      return;
    }
    if (node.nodeType !== 1) return;
    const tag = node.tagName.toLowerCase();

    if (tag === 'sc-if') {
      const v = lookup(scope, soleHole(node.getAttribute('value') || '') || 'false');
      if (v) for (const c of node.childNodes) build(c, scope, out);
      return;
    }
    if (tag === 'sc-for') {
      const list = lookup(scope, soleHole(node.getAttribute('list') || '') || '') || [];
      const as = node.getAttribute('as') || 'item';
      list.forEach((item, i) => {
        const inner = Object.create(scope);
        inner[as] = item;
        inner.$index = i;
        for (const c of node.childNodes) build(c, inner, out);
      });
      return;
    }

    const el = document.createElementNS(node.namespaceURI, node.localName);
    el.__handlers = {};
    for (const attr of node.attributes) {
      const name = attr.name;
      if (name.startsWith('hint-')) continue;
      const lower = name.toLowerCase();
      if (lower.startsWith('on')) {
        const key = soleHole(attr.value);
        const fn = key ? lookup(scope, key) : null;
        if (typeof fn === 'function') el.__handlers[lower.slice(2)] = fn;
        continue;
      }
      const key = soleHole(attr.value);
      if (key !== null) {
        const v = lookup(scope, key);
        if (v === false || v == null) continue;
        if (v === true) { el.setAttribute(name, BOOL_ATTRS.has(lower) ? '' : 'true'); continue; }
        el.setAttribute(name, String(v));
      } else {
        el.setAttribute(name, attr.value.indexOf('{{') >= 0 ? fillText(attr.value, scope) : attr.value);
      }
    }
    const kids = [];
    for (const c of node.childNodes) build(c, scope, kids);
    for (const k of kids) el.appendChild(k);
    out.push(el);
  }

  function bindHandlers(el, handlers) {
    const prev = el.__bound || {};
    for (const ev of Object.keys(prev)) {
      if (prev[ev] !== handlers[ev]) {
        el.removeEventListener(ev, el.__wrapped[ev]);
        delete el.__wrapped[ev];
      }
    }
    el.__wrapped = el.__wrapped || {};
    for (const ev of Object.keys(handlers)) {
      if (prev[ev] === handlers[ev] && el.__wrapped[ev]) continue;
      const fn = handlers[ev];
      el.__wrapped[ev] = (e) => fn(e);
      el.addEventListener(ev, el.__wrapped[ev]);
    }
    el.__bound = Object.assign({}, handlers);
  }

  function sameNode(a, b) {
    return a.nodeType === b.nodeType && (a.nodeType !== 1 || a.tagName === b.tagName);
  }

  function patch(oldEl, newEl, isRoot) {
    if (!isRoot) patchAttrs(oldEl, newEl);
    patchKids(oldEl, newEl);
  }

  function patchAttrs(oldEl, newEl) {
    for (const a of Array.from(oldEl.attributes)) {
      if (!newEl.hasAttribute(a.name)) oldEl.removeAttribute(a.name);
    }
    for (const a of newEl.attributes) {
      if (oldEl.getAttribute(a.name) !== a.value) oldEl.setAttribute(a.name, a.value);
    }
    bindHandlers(oldEl, newEl.__handlers || {});
  }

  function patchKids(oldEl, newEl) {
    const oldKids = Array.from(oldEl.childNodes);
    const newKids = Array.from(newEl.childNodes);
    const n = Math.max(oldKids.length, newKids.length);
    for (let i = 0; i < n; i++) {
      const o = oldKids[i], nw = newKids[i];
      if (!nw) { oldEl.removeChild(o); continue; }
      if (!o) { oldEl.appendChild(adopt(nw)); continue; }
      if (!sameNode(o, nw)) { oldEl.replaceChild(adopt(nw), o); continue; }
      if (o.nodeType === 3) { if (o.nodeValue !== nw.nodeValue) o.nodeValue = nw.nodeValue; continue; }
      patch(o, nw);
    }
  }

  function adopt(node) {
    if (node.nodeType === 1) {
      bindHandlers(node, node.__handlers || {});
      for (const c of node.childNodes) adopt(c);
    }
    return node;
  }

  window.SGMount = function (Component, props) {
    const tpl = document.getElementById('sg-template');
    const root = document.getElementById('sg-root');
    const inst = new Component(props || {});
    if (!inst.state) inst.state = {};
    let first = true;
    inst.__render = function () {
      const vals = Object.assign({}, inst.props, inst.renderVals ? inst.renderVals() : {});
      const holder = document.createElement('div');
      const out = [];
      for (const c of tpl.content.childNodes) build(c, vals, out);
      for (const o of out) holder.appendChild(o);
      if (first) {
        root.innerHTML = '';
        for (const c of Array.from(holder.childNodes)) root.appendChild(adopt(c));
      } else {
        patch(root, holder, true);
      }
    };
    inst.__render();
    first = false;
    window.SGPage = inst;
    window.SGSetProps = function (o) { Object.assign(inst.props, o); inst.__render(); };
    if (inst.componentDidMount) inst.componentDidMount();
    window.addEventListener('pagehide', () => { if (inst.componentWillUnmount) inst.componentWillUnmount(); });
    return inst;
  };
})();
