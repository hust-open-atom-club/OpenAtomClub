---
layout: single
title: "DSH 插件索引"
permalink: /plugins/dsh/
excerpt: "俱乐部维护的 DeepSeek Harness 插件清单：俱乐部自研插件与同学常用的社区插件。"
author_profile: false
toc: false
---

DSH（DeepSeek Harness）支持**自定义插件索引**：把索引源地址加进去，就能在插件页的「发现」标签里浏览并安装插件。

俱乐部把自己开发的插件和同学常用的社区插件维护在 [plugins.jsonl]({{ '/assets/dsh-plugins/plugins.jsonl' | relative_url }}) 里，构建出符合 DSH 索引格式的 [index.json]({{ '/assets/dsh-plugins/index.json' | relative_url }})。你可以把索引源加进 DSH，也可以直接安装下面列出的插件。

<h2>在 DSH 里添加索引源</h2>

<ol class="dshp-steps">
  <li>打开 <strong>插件</strong> 页面，在 <strong>实验性插件</strong> 下开启 <strong>自定义插件索引</strong>。</li>
  <li>切换到 <strong>发现</strong> 标签，点击 <strong>添加索引源</strong>。</li>
  <li>粘贴下面的地址并确认，之后就能在这里浏览和安装插件。</li>
</ol>

<div class="dshp-index-url">
  <code id="dshp-index-url">https://hust.openatom.club/assets/dsh-plugins/index.json</code>
  <button type="button" class="dshp-copy" data-copy-target="dshp-index-url">复制</button>
</div>

<p class="dshp-note">索引只是第三方清单，DSH 会校验格式但不会核实其中的声明；安装前请确认弹窗里显示的来源。命令行安装同样可用：<code>dsh plugin add &lt;包名&gt;@&lt;版本&gt;</code>。</p>

<h2>插件清单</h2>

<div class="dshp" id="dshp-app" data-src="{{ '/assets/dsh-plugins/plugins.jsonl' | relative_url }}">
  <div class="dshp-toolbar">
    <input id="dshp-search" class="dshp-search" type="search" placeholder="搜索插件名称、描述或关键词" aria-label="搜索插件" />
    <div class="dshp-filters" id="dshp-filters" role="group" aria-label="按分类筛选"></div>
    <span class="dshp-count" id="dshp-count"></span>
  </div>
  <p class="dshp-status" id="dshp-status">正在加载插件清单…</p>
  <div class="dshp-grid" id="dshp-list"></div>

  <noscript>
    <p>插件清单由 JavaScript 渲染，请启用 JavaScript，或直接查看 <a href="{{ '/assets/dsh-plugins/plugins.jsonl' | relative_url }}">plugins.jsonl</a> 原始文件。</p>
  </noscript>
</div>

<h2>维护方式</h2>

<p>插件清单的唯一数据源是 <code>assets/dsh-plugins/plugins.jsonl</code>：第一行是索引头，之后每行一个插件，空行和以 <code>#</code> 开头的行会被忽略。</p>

<ol class="dshp-steps">
  <li>在 JSONL 里新增或修改插件记录，版本号、发布时间和安装来源要写准确。</li>
  <li>运行 <code>node scripts/build-dsh-index.mjs</code> 重新生成 <code>assets/dsh-plugins/index.json</code>。</li>
  <li>把两个文件一起提交，通过 PR 合并；CI 会检查 <code>index.json</code> 是否与 JSONL 一致。</li>
</ol>

<p>npm 上的新版本由每天一次的 workflow 自动检查并开 PR；Git 来源和多版本的插件仍按上面的步骤手动维护。</p>

<p>字段说明见 <a href="https://github.com/hust-open-atom-club/OpenAtomClub/blob/master/assets/dsh-plugins/README.md" target="_blank" rel="noopener noreferrer">assets/dsh-plugins/README.md</a>。</p>

<style>
  .dshp-steps { padding-left: 1.2em; }
  .dshp-steps li { margin: 0.35em 0; }

  .dshp-index-url {
    display: flex;
    align-items: center;
    gap: 12px;
    flex-wrap: wrap;
    margin: 1em 0;
    padding: 12px 16px;
    border: 1px solid #e5e7eb;
    border-left: 4px solid #0d9488;
    border-radius: 8px;
    background: #f8fafc;
  }
  .dshp-index-url code {
    flex: 1 1 280px;
    word-break: break-all;
    background: transparent;
    padding: 0;
  }

  .dshp-copy {
    padding: 5px 14px;
    border: 1px solid #cbd5e1;
    border-radius: 999px;
    background: #fff;
    color: #0f766e;
    font-size: 13px;
    cursor: pointer;
    transition: all 0.2s ease;
  }
  .dshp-copy:hover { background: #0d9488; border-color: #0d9488; color: #fff; }

  .dshp-note { color: #64748b; font-size: 0.9em; }

  .dshp-toolbar {
    display: flex;
    align-items: center;
    gap: 12px;
    flex-wrap: wrap;
    margin-bottom: 16px;
  }
  .dshp-search {
    flex: 1 1 260px;
    padding: 8px 12px;
    border: 1px solid #cbd5e1;
    border-radius: 8px;
    font-size: 0.95em;
  }
  .dshp-search:focus { outline: 2px solid #99f6e4; border-color: #0d9488; }

  .dshp-filters { display: flex; gap: 8px; flex-wrap: wrap; }
  .dshp-filter {
    padding: 5px 14px;
    border: 1px solid #cbd5e1;
    border-radius: 999px;
    background: #fff;
    color: #475569;
    font-size: 13px;
    cursor: pointer;
  }
  .dshp-filter[aria-pressed="true"] { background: #0d9488; border-color: #0d9488; color: #fff; }

  .dshp-count { color: #64748b; font-size: 13px; margin-left: auto; }
  .dshp-status { color: #64748b; }

  .dshp-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
    gap: 18px;
    margin-top: 4px;
  }

  .dshp-card {
    display: flex;
    flex-direction: column;
    gap: 10px;
    padding: 18px;
    border: 1px solid #e5e7eb;
    border-radius: 12px;
    background: #fff;
    transition: transform 0.25s ease, box-shadow 0.25s ease, border-color 0.25s ease;
  }
  .dshp-card:hover {
    transform: translateY(-3px);
    border-color: #99f6e4;
    box-shadow: 0 8px 24px rgba(13, 148, 136, 0.12);
  }

  .dshp-card-head { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }
  .dshp-card-head h3 { margin: 0; font-size: 1.05em; color: #1e293b; }
  .dshp-icon { width: 30px; height: 30px; border-radius: 8px; flex-shrink: 0; }
  .dshp-badge {
    padding: 2px 10px;
    border-radius: 999px;
    background: #ecfdf5;
    color: #0f766e;
    font-size: 12px;
  }

  .dshp-desc { margin: 0; color: #475569; font-size: 0.92em; line-height: 1.65; }

  .dshp-meta {
    display: grid;
    grid-template-columns: auto 1fr;
    gap: 2px 10px;
    margin: 0;
    font-size: 12.5px;
    color: #64748b;
  }
  .dshp-meta dt { color: #94a3b8; }
  .dshp-meta dd { margin: 0; word-break: break-word; }

  .dshp-install {
    display: flex;
    align-items: center;
    gap: 8px;
    padding: 8px 10px;
    border-radius: 8px;
    background: #0f172a;
    overflow-x: auto;
  }
  .dshp-install code { flex: 1; background: transparent; color: #e2e8f0; font-size: 12.5px; white-space: nowrap; padding: 0; }
  .dshp-install .dshp-copy { flex-shrink: 0; background: #1e293b; border-color: #334155; color: #99f6e4; }

  .dshp-links { display: flex; gap: 14px; font-size: 13px; }
  .dshp-links a { color: #0f766e; text-decoration: none; }
  .dshp-links a:hover { text-decoration: underline; }

  @media (max-width: 600px) {
    .dshp-grid { grid-template-columns: 1fr; }
    .dshp-count { margin-left: 0; }
  }
</style>

<script>
(function () {
  var root = document.getElementById('dshp-app');
  if (!root) return;

  var statusEl = document.getElementById('dshp-status');
  var listEl = document.getElementById('dshp-list');
  var filtersEl = document.getElementById('dshp-filters');
  var countEl = document.getElementById('dshp-count');
  var searchEl = document.getElementById('dshp-search');
  var state = { query: '', category: 'all' };
  var header = null;
  var plugins = [];

  function pick(text) {
    if (text === undefined || text === null) return '';
    if (typeof text === 'string') return text;
    return text.zh || text.en || '';
  }

  // 按 SemVer 规则比较：先数值段，再按优先级比较预发布标识，忽略 build metadata。
  function parseVersion(value) {
    var match = /^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)(?:-([0-9A-Za-z.-]+))?(?:\+[0-9A-Za-z.-]+)?$/.exec(String(value));
    if (!match) return null;
    return {
      major: Number(match[1]),
      minor: Number(match[2]),
      patch: Number(match[3]),
      prerelease: match[4] ? match[4].split('.') : []
    };
  }

  function compareVersions(a, b) {
    var pa = parseVersion(a);
    var pb = parseVersion(b);
    if (!pa || !pb) return String(a).localeCompare(String(b));
    var diff = pa.major - pb.major || pa.minor - pb.minor || pa.patch - pb.patch;
    if (diff !== 0) return diff;
    if (pa.prerelease.length === 0 && pb.prerelease.length === 0) return 0;
    if (pa.prerelease.length === 0) return 1;
    if (pb.prerelease.length === 0) return -1;
    var length = Math.max(pa.prerelease.length, pb.prerelease.length);
    for (var i = 0; i < length; i += 1) {
      var left = pa.prerelease[i];
      var right = pb.prerelease[i];
      if (left === undefined) return -1;
      if (right === undefined) return 1;
      var leftNumeric = /^\d+$/.test(left);
      var rightNumeric = /^\d+$/.test(right);
      if (leftNumeric && rightNumeric) {
        if (Number(left) !== Number(right)) return Number(left) - Number(right);
      } else if (leftNumeric) {
        return -1;
      } else if (rightNumeric) {
        return 1;
      } else if (left !== right) {
        return left < right ? -1 : 1;
      }
    }
    return 0;
  }

  function latestVersion(plugin) {
    return plugin.versions.slice().sort(function (a, b) {
      return compareVersions(b.version, a.version);
    })[0];
  }

  function matches(plugin) {
    if (state.category !== 'all' && (!plugin.metadata || plugin.metadata.category !== state.category)) return false;
    var query = state.query.trim().toLowerCase();
    if (!query) return true;
    var metadata = plugin.metadata || {};
    var haystack = [
      plugin.name,
      pick(plugin.title),
      pick(plugin.description),
      plugin.author || '',
      (metadata.keywords || []).join(' '),
      (metadata.labels || []).join(' ')
    ].join(' ').toLowerCase();
    return haystack.indexOf(query) >= 0;
  }

  // 只接受 http(s) 链接，避免 JSONL 里出现 javascript: 之类的协议被写进 href。
  function isHttpUrl(value) {
    return typeof value === 'string' && /^https?:\/\//i.test(value.trim());
  }

  // 图标可以是 https/data: 绝对地址，也可以相对 JSONL 所在目录。
  function resolveIcon(value) {
    if (typeof value !== 'string' || value.trim() === '') return '';
    if (isHttpUrl(value) || /^data:/i.test(value)) return value;
    try {
      return new URL(value, new URL(root.getAttribute('data-src'), window.location.href)).href;
    } catch (error) {
      return '';
    }
  }

  function el(tag, className, text) {
    var node = document.createElement(tag);
    if (className) node.className = className;
    if (text !== undefined) node.textContent = text;
    return node;
  }

  function makeCard(plugin) {
    var card = el('article', 'dshp-card');
    var head = el('div', 'dshp-card-head');
    var iconSrc = resolveIcon(plugin.icon);
    if (iconSrc) {
      var icon = document.createElement('img');
      icon.className = 'dshp-icon';
      icon.alt = '';
      icon.loading = 'lazy';
      icon.src = iconSrc;
      head.appendChild(icon);
    }
    head.appendChild(el('h3', '', pick(plugin.title) || plugin.name));
    var metadata = plugin.metadata || {};
    var categories = header && header.metadata ? header.metadata.categories || {} : {};
    var category = categories[metadata.category];
    if (category) head.appendChild(el('span', 'dshp-badge', pick(category.title)));
    card.appendChild(head);

    if (plugin.description) card.appendChild(el('p', 'dshp-desc', pick(plugin.description)));

    var version = latestVersion(plugin);
    var meta = el('dl', 'dshp-meta');
    function row(label, value) {
      meta.appendChild(el('dt', '', label));
      meta.appendChild(el('dd', '', value));
    }
    if (plugin.author) row('作者', plugin.author);
    if (version) row('最新版本', version.version);
    var dshRange = version && version.engines ? version.engines.dsh : '';
    row('DSH 版本', dshRange || '不限');
    var labels = header && header.metadata ? header.metadata.labels || {} : {};
    if (metadata.labels && metadata.labels.length) {
      row('标签', metadata.labels.map(function (id) { return labels[id] ? pick(labels[id].title) : id; }).join(' · '));
    }
    card.appendChild(meta);

    if (version) {
      var install = el('div', 'dshp-install');
      install.appendChild(el('code', '', 'dsh plugin add ' + plugin.name + '@' + version.version));
      var copy = el('button', 'dshp-copy', '复制');
      copy.type = 'button';
      copy.setAttribute('data-copy-text', 'dsh plugin add ' + plugin.name + '@' + version.version);
      install.appendChild(copy);
      card.appendChild(install);
    }

    var links = el('div', 'dshp-links');
    if (isHttpUrl(plugin.homepage)) {
      var home = el('a', '', '主页');
      home.href = plugin.homepage;
      home.target = '_blank';
      home.rel = 'noopener noreferrer';
      links.appendChild(home);
    }
    if (plugin.repository && isHttpUrl(plugin.repository.url)) {
      var repo = el('a', '', '源码');
      repo.href = plugin.repository.url;
      repo.target = '_blank';
      repo.rel = 'noopener noreferrer';
      links.appendChild(repo);
    }
    if (links.childNodes.length) card.appendChild(links);
    return card;
  }

  function renderFilters() {
    var categories = header && header.metadata ? header.metadata.categories || {} : {};
    var entries = [['all', '全部']].concat(Object.keys(categories).map(function (id) {
      return [id, pick(categories[id].title)];
    }));
    filtersEl.textContent = '';
    entries.forEach(function (entry) {
      var button = el('button', 'dshp-filter', entry[1]);
      button.type = 'button';
      button.setAttribute('data-category', entry[0]);
      button.setAttribute('aria-pressed', String(state.category === entry[0]));
      filtersEl.appendChild(button);
    });
  }

  function render() {
    listEl.textContent = '';
    var visible = plugins.filter(matches);
    visible.forEach(function (plugin) { listEl.appendChild(makeCard(plugin)); });
    countEl.textContent = state.query || state.category !== 'all'
      ? '匹配 ' + visible.length + ' / ' + plugins.length + ' 个插件'
      : '共 ' + plugins.length + ' 个插件';
    if (visible.length === 0 && plugins.length > 0) {
      listEl.appendChild(el('p', 'dshp-status', '没有匹配的插件，换个关键词或分类试试。'));
    }
  }

  function copyText(text, button) {
    function flash(label) {
      var original = button.textContent;
      button.textContent = label;
      window.setTimeout(function () { button.textContent = original; }, 1500);
    }
    function done() { flash('已复制'); }
    function fail() { flash('复制失败'); }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(done, fail);
      return;
    }
    var area = document.createElement('textarea');
    area.value = text;
    area.setAttribute('readonly', '');
    area.style.position = 'fixed';
    area.style.opacity = '0';
    document.body.appendChild(area);
    area.select();
    try { document.execCommand('copy'); done(); } catch (error) { fail(); }
    document.body.removeChild(area);
  }

  document.addEventListener('click', function (event) {
    var button = event.target.closest ? event.target.closest('[data-copy-text], [data-copy-target]') : null;
    if (!button) return;
    var text = button.getAttribute('data-copy-text');
    if (!text) {
      var target = document.getElementById(button.getAttribute('data-copy-target'));
      text = target ? target.textContent : '';
    }
    copyText(text, button);
  });

  filtersEl.addEventListener('click', function (event) {
    var button = event.target.closest ? event.target.closest('.dshp-filter') : null;
    if (!button) return;
    state.category = button.getAttribute('data-category');
    renderFilters();
    render();
  });

  searchEl.addEventListener('input', function () {
    state.query = searchEl.value;
    render();
  });

  fetch(root.getAttribute('data-src'), { cache: 'no-cache' })
    .then(function (response) {
      if (!response.ok) throw new Error('HTTP ' + response.status);
      return response.text();
    })
    .then(function (text) {
      var records = text.split(/\r?\n/).filter(function (line) {
        var trimmed = line.trim();
        return trimmed !== '' && trimmed.charAt(0) !== '#';
      }).map(function (line) { return JSON.parse(line); });
      header = records.length && records[0].index ? records[0].index : null;
      plugins = records.filter(function (record) { return !record.index; });
      statusEl.style.display = 'none';
      renderFilters();
      render();
    })
    .catch(function (error) {
      statusEl.textContent = '插件清单加载失败（' + error.message + '），可以查看原始 JSONL 文件。';
    });
})();
</script>
