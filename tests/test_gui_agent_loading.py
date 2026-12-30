import json
import os
import re
import shutil
import subprocess
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read_repo_file(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def parse_yaml_top_level_block(text, key):
    lines = text.splitlines()
    block = []
    in_block = False
    for line in lines:
        if not in_block:
            if re.match(rf"^{re.escape(key)}\s*:", line):
                in_block = True
                block.append(line)
            continue
        if line == "" or line.startswith((" ", "\t", "#")):
            block.append(line)
        else:
            break
    return "\n".join(block)


def evaluate_liquid_if_blocks(text, truthy_conditions):
    """Evaluate nested Liquid {% if ... %}...{% else %}...{% endif %} blocks."""
    token_re = re.compile(r"\{%-?\s*(if\s+.+?|else|endif)\s*-?%\}", re.S)
    stack = [{"active": True, "branch_taken": True, "parts": []}]
    pos = 0

    for match in token_re.finditer(text):
        chunk = text[pos : match.start()]
        if all(frame["active"] for frame in stack):
            stack[-1]["parts"].append(chunk)
        pos = match.end()

        tag = match.group(1).strip()
        if tag.startswith("if "):
            cond = tag[3:].strip()
            cond_true = cond in truthy_conditions
            parent_active = all(frame["active"] for frame in stack)
            stack.append(
                {
                    "active": parent_active and cond_true,
                    "branch_taken": cond_true,
                    "parts": [],
                }
            )
        elif tag == "else":
            if len(stack) == 1:
                raise AssertionError("Unmatched {% else %} tag")
            parent_active = all(frame["active"] for frame in stack[:-1])
            frame = stack[-1]
            frame["active"] = parent_active and not frame["branch_taken"]
            frame["branch_taken"] = True
        elif tag == "endif":
            if len(stack) == 1:
                raise AssertionError("Unmatched {% endif %} tag")
            frame = stack.pop()
            if all(parent["active"] for parent in stack):
                stack[-1]["parts"].extend(frame["parts"])

    if len(stack) != 1:
        raise AssertionError("Unclosed {% if %} tag")

    stack[0]["parts"].append(text[pos:])
    return "".join(stack[0]["parts"])


NODE_RUNTIME_HARNESS = r"""
const fs = require('node:fs');
const vm = require('node:vm');

const bundlePath = process.argv[1];
const headPath = process.argv[2];
const bundleCode = fs.readFileSync(bundlePath, 'utf8');
const headHtml = fs.readFileSync(headPath, 'utf8');

function extractBootstrapScript(html) {
  const m = html.match(/<script>([\s\S]*?)<\/script>/);
  if (!m) throw new Error('Bootstrap <script> not found in _includes/head/custom.html');
  return m[1];
}

class FakeClassList {
  constructor(el) {
    this.el = el;
    this._set = new Set();
  }
  syncFromString(str) {
    this._set = new Set(String(str || '').trim().split(/\s+/).filter(Boolean));
  }
  toString() {
    return Array.from(this._set).join(' ');
  }
  add(...cls) {
    cls.forEach(c => this._set.add(c));
  }
  remove(...cls) {
    cls.forEach(c => this._set.delete(c));
  }
  toggle(cls, force) {
    if (force === undefined) {
      if (this._set.has(cls)) { this._set.delete(cls); return false; }
      this._set.add(cls); return true;
    }
    if (force) { this._set.add(cls); return true; }
    this._set.delete(cls); return false;
  }
  contains(cls) {
    return this._set.has(cls);
  }
  get length() {
    return this._set.size;
  }
  [Symbol.iterator]() {
    return this._set[Symbol.iterator]();
  }
}

class FakeElement {
  constructor(tagName, ownerDocument) {
    this.tagName = String(tagName).toUpperCase();
    this.nodeType = 1;
    this.ownerDocument = ownerDocument;
    this.parentNode = null;
    this.children = [];
    this.attributes = new Map();
    this.dataset = {};
    this.style = {};
    this.listeners = new Map();
    this.classList = new FakeClassList(this);
    this._id = '';
    this._innerHTML = '';
    this._textContent = '';
    this.value = '';
    this.scrollTop = 0;
    this.offsetWidth = 380;
    this.offsetHeight = 300;
    this.offsetParent = {};
    this.focused = false;
  }
  get id() { return this._id; }
  set id(v) { this._id = String(v); }
  get className() { return this.classList.toString(); }
  set className(v) { this.classList.syncFromString(v); }
  get textContent() { return this._textContent; }
  set textContent(v) {
    this._textContent = String(v);
    this._innerHTML = this._textContent
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;');
  }
  get innerText() { return this._textContent; }
  get innerHTML() { return this._innerHTML; }
  set innerHTML(html) {
    this._innerHTML = String(html);
    this.children = [];
    // Populate minimal interactive descendants needed by ControlPanel and head bootstrap
    const classes = [
      'ga-panel-header', 'ga-panel-drag-handle', 'ga-panel-title',
      'ga-btn-close', 'ga-btn-minimize', 'ga-btn-send', 'ga-panel-body',
      'ga-btn-clear-history', 'ga-history-list', 'ga-status-text',
      'ga-status-dot', 'ga-progress-bar', 'ga-progress-fill',
      'ga-bootstrap-close', 'ga-bootstrap-status-text',
      'ga-cursor-ring', 'ga-cursor-dot', 'ga-cursor-ripple'
    ];
    for (const cls of classes) {
      if (this._innerHTML.includes(cls)) {
        const child = new FakeElement('div', this.ownerDocument);
        child.className = cls;
        this.appendChild(child);
      }
    }
    if (this._innerHTML.includes('id="ga-command-input"')) {
      const input = new FakeElement('input', this.ownerDocument);
      input.id = 'ga-command-input';
      input.className = 'ga-input ga-command-input';
      this.appendChild(input);
    }
  }
  setAttribute(k, v) { this.attributes.set(k, String(v)); }
  getAttribute(k) { return this.attributes.has(k) ? this.attributes.get(k) : null; }
  removeAttribute(k) { this.attributes.delete(k); }
  hasAttribute(k) { return this.attributes.has(k); }
  appendChild(child) {
    if (child.parentNode) child.parentNode.removeChild(child);
    child.parentNode = this;
    this.children.push(child);
    return child;
  }
  removeChild(child) {
    const idx = this.children.indexOf(child);
    if (idx !== -1) this.children.splice(idx, 1);
    child.parentNode = null;
    return child;
  }
  replaceChild(newChild, oldChild) {
    const idx = this.children.indexOf(oldChild);
    if (idx === -1) return oldChild;
    oldChild.parentNode = null;
    newChild.parentNode = this;
    this.children[idx] = newChild;
    return oldChild;
  }
  addEventListener(type, fn) {
    if (!this.listeners.has(type)) this.listeners.set(type, []);
    this.listeners.get(type).push(fn);
  }
  removeEventListener(type, fn) {
    const arr = this.listeners.get(type);
    if (!arr) return;
    const idx = arr.indexOf(fn);
    if (idx !== -1) arr.splice(idx, 1);
  }
  dispatchEvent(ev) {
    ev.target = ev.target || this;
    ev.preventDefault = ev.preventDefault || (() => {});
    const arr = this.listeners.get(ev.type) || [];
    for (const fn of [...arr]) fn(ev);
  }
  click() {
    this.dispatchEvent({ type: 'click', target: this });
  }
  focus() { this.focused = true; }
  getBoundingClientRect() {
    return { left: 10, top: 10, right: 110, bottom: 50, width: 100, height: 40 };
  }
  matchesSelector(sel) {
    if (sel.startsWith('#')) return this.id === sel.slice(1);
    if (sel.startsWith('.')) return this.classList.contains(sel.slice(1));
    return this.tagName.toLowerCase() === sel.toLowerCase();
  }
  closest(sel) {
    let cur = this;
    while (cur) {
      if (cur.matchesSelector(sel)) return cur;
      cur = cur.parentNode;
    }
    return null;
  }
  querySelector(sel) {
    for (const c of this.children) {
      if (c.matchesSelector(sel)) return c;
      const found = c.querySelector(sel);
      if (found) return found;
    }
    return null;
  }
  querySelectorAll(sel) {
    const out = [];
    const parts = sel.split(',').map(s => s.trim());
    const walk = (node) => {
      for (const c of node.children) {
        if (parts.some(p => c.matchesSelector(p))) out.push(c);
        walk(c);
      }
    };
    walk(this);
    return out;
  }
}

function createStorage() {
  const store = new Map();
  let writes = 0;
  return {
    get writes() { return writes; },
    getItem(k) { return store.has(k) ? store.get(k) : null; },
    setItem(k, v) { writes++; store.set(String(k), String(v)); },
    removeItem(k) { writes++; store.delete(String(k)); },
    clear() { writes++; store.clear(); }
  };
}

function createEnv({ withJQuery = true, guiAgentConfig = undefined } = {}) {
  const errors = [];
  const docListeners = new Map();
  const readyCallbacks = [];
  const observers = [];
  const localStorage = createStorage();
  const sessionStorage = createStorage();

  const document = {
    readyState: 'complete',
    documentElement: null,
    body: null,
    createElement(tag) { return new FakeElement(tag, document); },
    getElementById(id) {
      const find = (node) => {
        if (!node) return null;
        if (node.id === id) return node;
        for (const c of node.children) {
          const hit = find(c);
          if (hit) return hit;
        }
        return null;
      };
      return find(document.body);
    },
    querySelectorAll(sel) {
      return document.body.querySelectorAll(sel);
    },
    addEventListener(type, fn) {
      if (!docListeners.has(type)) docListeners.set(type, []);
      docListeners.get(type).push(fn);
    },
    removeEventListener(type, fn) {
      const arr = docListeners.get(type);
      if (!arr) return;
      const idx = arr.indexOf(fn);
      if (idx !== -1) arr.splice(idx, 1);
    },
    dispatchEvent(ev) {
      ev.preventDefault = ev.preventDefault || (() => {});
      const arr = docListeners.get(ev.type) || [];
      for (const fn of [...arr]) fn(ev);
    }
  };
  document.documentElement = new FakeElement('html', document);
  document.body = new FakeElement('body', document);
  document.documentElement.appendChild(document.body);

  class FakeMutationObserver {
    constructor(cb) {
      this.cb = cb;
      this.observed = [];
      observers.push(this);
    }
    observe(target, opts) { this.observed.push({ target, opts }); }
    disconnect() { this.disconnected = true; }
  }

  const fakeConsole = {
    log() {},
    info() {},
    warn() {},
    time() {},
    timeEnd() {},
    error(...args) { errors.push(args.map(String).join(' ')); }
  };

  const sandbox = {
    document,
    console: fakeConsole,
    localStorage,
    sessionStorage,
    MutationObserver: FakeMutationObserver,
    HTMLElement: FakeElement,
    Node: { ELEMENT_NODE: 1 },
    MouseEvent: class MouseEvent { constructor(type, opts) { this.type = type; Object.assign(this, opts); } },
    setTimeout(fn) { return 1; },
    clearTimeout() {},
    requestAnimationFrame(fn) { fn(); return 1; },
    getComputedStyle() { return { display: 'block', visibility: 'visible', opacity: '1', transform: 'none' }; },
    pageXOffset: 0,
    pageYOffset: 0,
    innerWidth: 1280,
    innerHeight: 800,
    screenX: 0,
    screenY: 0,
    location: { href: 'https://hust.openatom.club/' }
  };
  sandbox.window = sandbox;
  if (guiAgentConfig !== undefined) {
    sandbox.GUIAgentConfig = guiAgentConfig;
  }
  if (withJQuery) {
    const jQuery = function(target) {
      return {
        ready(fn) {
          readyCallbacks.push(fn);
        }
      };
    };
    sandbox.jQuery = jQuery;
    sandbox.$ = jQuery;
  }

  const context = vm.createContext(sandbox);
  function flushReady() {
    while (readyCallbacks.length > 0) {
      const fn = readyCallbacks.shift();
      fn();
    }
  }
  function countById(id) {
    let count = 0;
    const walk = (n) => {
      if (n.id === id) count++;
      for (const c of n.children) walk(c);
    };
    walk(document.body);
    return count;
  }

  return {
    sandbox,
    context,
    document,
    errors,
    observers,
    docListeners,
    localStorage,
    sessionStorage,
    flushReady,
    countById,
    run(code) { vm.runInContext(code, context); }
  };
}

async function main() {
  const results = {};

  // 1. Enabled single load + bootstrap handoff + keyboard & button interactions
  {
    const env = createEnv({
      withJQuery: true,
      guiAgentConfig: {
        enabled: true,
        ui: {
          autoStart: false,
          theme: 'auto',
          defaultPosition: 'bottom-right',
          shortcuts: { toggle: 'Ctrl+Shift+A', cancel: 'Escape' }
        }
      }
    });
    env.run(extractBootstrapScript(headHtml));
    const bootstrapBtnBefore = env.document.getElementById('ga-toggle-btn');
    const hadBootstrapAttr = bootstrapBtnBefore && bootstrapBtnBefore.getAttribute('data-ga-bootstrap') === 'true';

    env.run(bundleCode);
    env.flushReady();
    await new Promise(r => setImmediate(r));

    const toggleBtn = env.document.getElementById('ga-toggle-btn');
    const panel = env.document.getElementById('ga-control-panel');
    const initialHidden = panel ? panel.classList.contains('ga-hidden') : null;

    // Ctrl+Shift+A should open the panel
    env.document.dispatchEvent({ type: 'keydown', ctrlKey: true, shiftKey: true, key: 'A' });
    const openAfterShortcut = panel ? !panel.classList.contains('ga-hidden') : false;

    // Escape should close the panel
    env.document.dispatchEvent({ type: 'keydown', key: 'Escape' });
    const closedAfterEsc = panel ? panel.classList.contains('ga-hidden') : false;

    // Clicking toggle button opens the panel
    toggleBtn.click();
    const openAfterClick = panel ? !panel.classList.contains('ga-hidden') : false;

    const initializedBeforeDestroy = Boolean(
      env.sandbox.GUIAgent && env.sandbox.GUIAgent.instance && env.sandbox.GUIAgent.instance.initialized
    );
    const toggleBtnCountBeforeDestroy = env.countById('ga-toggle-btn');
    const panelCountBeforeDestroy = env.countById('ga-control-panel');
    const cursorCountBeforeDestroy = env.countById('gui-agent-cursor');
    const screenEffectCountBeforeDestroy = env.countById('ga-screen-effect');
    const keydownListenerCountBeforeDestroy = (env.docListeners.get('keydown') || []).length;

    // destroy() cleans up DOM, MutationObserver, and document listeners
    env.sandbox.GUIAgent.instance.destroy();
    env.document.dispatchEvent({ type: 'keydown', ctrlKey: true, shiftKey: true, key: 'A' });

    results.enabledSingle = {
      errors: env.errors,
      hadBootstrapAttr,
      bootstrapReplaced: toggleBtn ? toggleBtn.getAttribute('data-ga-bootstrap') === null : false,
      initialized: initializedBeforeDestroy,
      toggleBtnCount: toggleBtnCountBeforeDestroy,
      panelCount: panelCountBeforeDestroy,
      cursorCount: cursorCountBeforeDestroy,
      screenEffectCount: screenEffectCountBeforeDestroy,
      observerCount: env.observers.length,
      keydownListenerCount: keydownListenerCountBeforeDestroy,
      initialHidden,
      openAfterShortcut,
      closedAfterEsc,
      openAfterClick,
      destroyedInstanceIsNull: env.sandbox.GUIAgent.instance === null,
      destroyedBodyChildrenCount: env.document.body.children.length,
      destroyedObserverDisconnected: env.observers.every(o => o.disconnected === true),
      destroyedKeydownListenerCount: (env.docListeners.get('keydown') || []).length,
      destroyedMousemoveListenerCount: (env.docListeners.get('mousemove') || []).length,
      destroyedMouseupListenerCount: (env.docListeners.get('mouseup') || []).length
    };
  }

  // 2. Duplicate evaluation guard (even if bundle is executed twice, only one instance & listener)
  {
    const env = createEnv({
      withJQuery: true,
      guiAgentConfig: { enabled: true }
    });
    env.run(bundleCode);
    env.run(bundleCode);
    env.flushReady();
    await new Promise(r => setImmediate(r));

    const panel = env.document.getElementById('ga-control-panel');
    env.document.dispatchEvent({ type: 'keydown', ctrlKey: true, shiftKey: true, key: 'A' });
    const openAfterSingleToggle = panel ? !panel.classList.contains('ga-hidden') : false;

    results.duplicateEval = {
      errors: env.errors,
      initialized: Boolean(env.sandbox.GUIAgent && env.sandbox.GUIAgent.instance && env.sandbox.GUIAgent.instance.initialized),
      cursorCount: env.countById('gui-agent-cursor'),
      panelCount: env.countById('ga-control-panel'),
      observerCount: env.observers.length,
      keydownListenerCount: (env.docListeners.get('keydown') || []).length,
      openAfterSingleToggle
    };
  }

  // 3. Bootstrap click when window.GUIAgent.show is synchronous (returns undefined)
  {
    const env = createEnv({ withJQuery: true });
    let showCalled = 0;
    env.sandbox.GUIAgent = {
      show() {
        showCalled++;
        return undefined;
      }
    };
    let uncaught = null;
    try {
      env.run(extractBootstrapScript(headHtml));
      const btn = env.document.getElementById('ga-toggle-btn');
      btn.click();
    } catch (e) {
      uncaught = String(e);
    }
    results.bootstrapClick = {
      uncaught,
      errors: env.errors,
      showCalled
    };
  }

  // 4. Disabled configuration (enabled: false) -> zero DOM, observers, listeners, storage writes
  {
    const env = createEnv({
      withJQuery: true,
      guiAgentConfig: { enabled: false }
    });
    env.run(bundleCode);
    env.flushReady();
    await new Promise(r => setImmediate(r));

    results.disabledConfig = {
      errors: env.errors,
      instanceIsNull: env.sandbox.GUIAgent.instance === null,
      bodyChildrenCount: env.document.body.children.length,
      observerCount: env.observers.length,
      keydownListenerCount: (env.docListeners.get('keydown') || []).length,
      mousemoveListenerCount: (env.docListeners.get('mousemove') || []).length,
      localStorageWrites: env.localStorage.writes,
      sessionStorageWrites: env.sessionStorage.writes
    };
  }

  // 5. Loading without jQuery global does not throw ReferenceError
  {
    const env = createEnv({
      withJQuery: false,
      guiAgentConfig: { enabled: true }
    });
    let uncaught = null;
    try {
      env.run(bundleCode);
      await new Promise(r => setImmediate(r));
    } catch (e) {
      uncaught = String(e);
    }
    results.withoutJQuery = {
      uncaught,
      errors: env.errors,
      initialized: Boolean(env.sandbox.GUIAgent && env.sandbox.GUIAgent.instance && env.sandbox.GUIAgent.instance.initialized)
    };
  }

  process.stdout.write(JSON.stringify(results));
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
"""


class GUIAgentLoadingTest(unittest.TestCase):
    def test_config_defines_gui_agent_policy_without_duplicate_after_footer_script(self):
        config = read_repo_file("_config.yml")

        gui_agent_block = parse_yaml_top_level_block(config, "gui_agent")
        self.assertTrue(gui_agent_block, "gui_agent configuration block missing in _config.yml")
        enabled_match = re.search(r"^\s+enabled\s*:\s*(true|false)\s*$", gui_agent_block, re.M)
        self.assertIsNotNone(
            enabled_match,
            "gui_agent.enabled must be an explicit boolean (true/false) in _config.yml",
        )

        after_footer_block = parse_yaml_top_level_block(config, "after_footer_scripts")
        self.assertNotIn(
            "gui-agent.min.js",
            after_footer_block,
            "_config.yml after_footer_scripts must not duplicate gui-agent.min.js loading",
        )

    def test_single_template_script_entry_point_after_main_bundle(self):
        matches = []
        for directory in ("_includes", "_layouts"):
            base = os.path.join(ROOT, directory)
            for dirpath, _, filenames in os.walk(base):
                for filename in sorted(filenames):
                    full_path = os.path.join(dirpath, filename)
                    with open(full_path, encoding="utf-8") as f:
                        content = f.read()
                    count = content.count("gui-agent.min.js")
                    if count:
                        rel_path = os.path.relpath(full_path, ROOT).replace("\\", "/")
                        matches.append((rel_path, count))

        self.assertEqual(
            matches,
            [("_includes/scripts.html", 1)],
            f"gui-agent.min.js must have a single template entry in _includes/scripts.html, found: {matches}",
        )

        footer_custom = read_repo_file("_includes", "footer", "custom.html")
        self.assertNotIn("gui-agent.min.js", footer_custom)
        self.assertNotIn("GUIAgentConfig", footer_custom)

        scripts_html = read_repo_file("_includes", "scripts.html")
        self.assertIn("site.gui_agent.enabled == true", scripts_html)
        self.assertLess(
            scripts_html.index("main.min.js"),
            scripts_html.index("gui-agent.min.js"),
            "gui-agent.min.js must load after main.min.js (jQuery bundle)",
        )
        self.assertLess(
            scripts_html.index("window.GUIAgentConfig"),
            scripts_html.index("gui-agent.min.js"),
            "window.GUIAgentConfig must be defined before gui-agent.min.js loads",
        )

    def test_head_and_scss_are_gated_by_enabled_flag(self):
        head_custom = read_repo_file("_includes", "head", "custom.html")
        self.assertIn("site.gui_agent.enabled == true", head_custom)

        main_scss = read_repo_file("assets", "css", "main.scss")
        self.assertRegex(
            main_scss,
            r"(?s)\{%-?\s*if\s+site\.gui_agent\.enabled\s*==\s*true\s*-?%\}.*?@import\s+\"gui-agent/gui-agent\";.*?\{%-?\s*endif\s*-?%\}",
            "assets/css/main.scss must gate gui-agent SCSS import with site.gui_agent.enabled == true",
        )

    def test_rendered_page_enabled_and_disabled_injection_boundaries(self):
        head_custom = read_repo_file("_includes", "head", "custom.html")
        footer_custom = read_repo_file("_includes", "footer", "custom.html")
        scripts_html = read_repo_file("_includes", "scripts.html")
        main_scss = read_repo_file("assets", "css", "main.scss")
        config = read_repo_file("_config.yml")
        after_footer_block = parse_yaml_top_level_block(config, "after_footer_scripts")

        def render_all(enabled, auto_start=False):
            truthy = set()
            if enabled:
                truthy.add("site.gui_agent.enabled == true")
                truthy.add("site.gui_agent.enabled")
                if not auto_start:
                    truthy.add("site.gui_agent.enabled == true and site.gui_agent.auto_start != true")
                    truthy.add("site.gui_agent.enabled and site.gui_agent.auto_start != true")
            if auto_start:
                truthy.add("site.gui_agent.auto_start == true")

            rendered_head = evaluate_liquid_if_blocks(head_custom, truthy)
            rendered_footer = evaluate_liquid_if_blocks(footer_custom, truthy)
            rendered_scripts = evaluate_liquid_if_blocks(scripts_html, truthy)
            # Also account for unconditional after_footer_scripts entries in _config.yml
            if "gui-agent.min.js" in after_footer_block:
                rendered_scripts += '\n<script src="/assets/js/gui-agent.min.js"></script>\n'
            rendered_scss = evaluate_liquid_if_blocks(main_scss, truthy)
            return rendered_head + "\n" + rendered_footer + "\n" + rendered_scripts, rendered_scss

        enabled_html, enabled_scss = render_all(enabled=True, auto_start=False)
        self.assertEqual(
            enabled_html.count("gui-agent.min.js"),
            1,
            "Enabled page must load gui-agent.min.js exactly once",
        )
        self.assertEqual(enabled_html.count("window.GUIAgentConfig"), 1)
        self.assertIn("__gaBootstrapSetup", enabled_html)
        self.assertIn('@import "gui-agent/gui-agent";', enabled_scss)

        disabled_html, disabled_scss = render_all(enabled=False, auto_start=False)
        for token in (
            "gui-agent.min.js",
            "GUIAgentConfig",
            "ga-toggle-btn",
            "ga-control-panel",
            "__gaBootstrapSetup",
            "data-ga-bootstrap",
        ):
            self.assertNotIn(
                token,
                disabled_html,
                f"Disabled page must not inject {token!r}",
            )
        self.assertNotIn("gui-agent/gui-agent", disabled_scss)

    def test_maintenance_doc_matches_config_policy(self):
        doc_path = os.path.join(ROOT, "docs", "gui-agent.md")
        self.assertTrue(os.path.exists(doc_path), "docs/gui-agent.md must exist")
        doc = read_repo_file("docs", "gui-agent.md")
        config = read_repo_file("_config.yml")
        gui_agent_block = parse_yaml_top_level_block(config, "gui_agent")
        enabled_match = re.search(r"^\s+enabled\s*:\s*(true|false)\s*$", gui_agent_block, re.M)
        self.assertIsNotNone(enabled_match)
        expected_state = enabled_match.group(1)

        for required in (
            "gui_agent.enabled",
            f"enabled: {expected_state}",
            "_includes/scripts.html",
            "_includes/head/custom.html",
            "assets/css/main.scss",
            "Ctrl+Shift+A",
            "Escape",
            "npm run build:gui-agent",
        ):
            self.assertIn(required, doc, f"docs/gui-agent.md missing required detail: {required}")

    @unittest.skipUnless(shutil.which("node"), "node is required for runtime verification")
    def test_runtime_single_init_disabled_mode_and_bootstrap_handoff(self):
        bundle_path = os.path.join(ROOT, "assets", "js", "gui-agent.min.js")
        head_path = os.path.join(ROOT, "_includes", "head", "custom.html")
        proc = subprocess.run(
            ["node", "-e", NODE_RUNTIME_HARNESS, bundle_path, head_path],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(
            proc.returncode,
            0,
            f"Node runtime verification failed:\nSTDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}",
        )
        data = json.loads(proc.stdout)

        # 1. Enabled single load + basic interactions
        s1 = data["enabledSingle"]
        self.assertEqual(s1["errors"], [], f"Unexpected console errors: {s1['errors']}")
        self.assertTrue(s1["hadBootstrapAttr"])
        self.assertTrue(s1["bootstrapReplaced"])
        self.assertTrue(s1["initialized"])
        self.assertEqual(s1["toggleBtnCount"], 1)
        self.assertEqual(s1["panelCount"], 1)
        self.assertEqual(s1["cursorCount"], 1)
        self.assertEqual(s1["screenEffectCount"], 1)
        self.assertEqual(s1["observerCount"], 1)
        self.assertEqual(s1["keydownListenerCount"], 1)
        self.assertTrue(s1["initialHidden"])
        self.assertTrue(s1["openAfterShortcut"])
        self.assertTrue(s1["closedAfterEsc"])
        self.assertTrue(s1["openAfterClick"])
        self.assertTrue(s1["destroyedInstanceIsNull"])
        self.assertEqual(s1["destroyedBodyChildrenCount"], 0)
        self.assertTrue(s1["destroyedObserverDisconnected"])
        self.assertEqual(s1["destroyedKeydownListenerCount"], 0)
        self.assertEqual(s1["destroyedMousemoveListenerCount"], 0)
        self.assertEqual(s1["destroyedMouseupListenerCount"], 0)

        # 2. Duplicate script evaluation guard
        s2 = data["duplicateEval"]
        self.assertEqual(s2["errors"], [], f"Unexpected console errors on duplicate eval: {s2['errors']}")
        self.assertTrue(s2["initialized"])
        self.assertEqual(s2["cursorCount"], 1)
        self.assertEqual(s2["panelCount"], 1)
        self.assertEqual(s2["observerCount"], 1)
        self.assertEqual(s2["keydownListenerCount"], 1)
        self.assertTrue(s2["openAfterSingleToggle"], "Duplicate load caused Ctrl+Shift+A double-toggle")

        # 3. Bootstrap click compatibility
        s3 = data["bootstrapClick"]
        self.assertIsNone(s3["uncaught"], f"Bootstrap click threw: {s3['uncaught']}")
        self.assertEqual(s3["errors"], [])
        self.assertEqual(s3["showCalled"], 1)

        # 4. Disabled configuration -> zero side effects
        s4 = data["disabledConfig"]
        self.assertEqual(s4["errors"], [])
        self.assertTrue(s4["instanceIsNull"])
        self.assertEqual(s4["bodyChildrenCount"], 0)
        self.assertEqual(s4["observerCount"], 0)
        self.assertEqual(s4["keydownListenerCount"], 0)
        self.assertEqual(s4["mousemoveListenerCount"], 0)
        self.assertEqual(s4["localStorageWrites"], 0)
        self.assertEqual(s4["sessionStorageWrites"], 0)

        # 5. Loading without jQuery global
        s5 = data["withoutJQuery"]
        self.assertIsNone(s5["uncaught"], f"Loading without jQuery threw: {s5['uncaught']}")
        self.assertEqual(s5["errors"], [])
        self.assertTrue(s5["initialized"])


if __name__ == "__main__":
    unittest.main()
