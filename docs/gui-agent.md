# GUI Agent 维护与启用说明

GUI Agent 是本站内置的纯前端网页导航助手，用于在站点页面内通过规则与关键词匹配定位链接并执行可视化点击导航。

## 生产环境启用策略

- 当前默认在生产主站所有基于 `_layouts/default.html` 的页面中启用，但保持**默认折叠、按需唤起**：
  - `_config.yml` 中 `gui_agent.enabled: true`
  - `_config.yml` 中 `gui_agent.auto_start: false`
- `gui_agent.enabled` 是全站唯一总开关。将其改为 `false`（或移除该配置）后重新构建站点，所有 GUI Agent 脚本、首屏引导片段、样式、快捷键与 DOM 观察器均不会注入页面。

## 配置开关与唯一加载入口

配置文件位于 `_config.yml`：

```yaml
gui_agent:
  enabled: true
  auto_start: false
  theme: "auto"
  position: "bottom-right"
  shortcuts:
    toggle: "Ctrl+Shift+A"
    cancel: "Escape"
```

所有注入点均由 `site.gui_agent.enabled == true` 统一控制，严禁在 `after_footer_scripts` 或 `_includes/footer/custom.html` 中再次引入 `gui-agent.min.js`：

| 文件 | 作用 | 关闭时行为 |
| --- | --- | --- |
| `_includes/scripts.html` | **唯一脚本加载入口**：在 `main.min.js` 之后输出 `window.GUIAgentConfig` 并加载 `/assets/js/gui-agent.min.js` | 不输出配置与 `<script>` 标签 |
| `_includes/head/custom.html` | 在 `auto_start != true` 时注入首屏轻量触发按钮与恢复占位面板样式/脚本，减少首屏闪烁 | 不输出 `<style>` 与内联 `<script>` |
| `assets/css/main.scss` | 条件导入 `@import "gui-agent/gui-agent";` | 不编译任何 `_sass/gui-agent/` 样式 |

`assets/js/gui-agent/main.js` 内部还保留了单次加载保护（`window.GUIAgent.__loaded` 与 `window.GUIAgent.instance`），即使脚本被意外重复执行也不会重复初始化实例或重复注册监听器。

## 用户可见行为与浏览器副作用

启用后，页面会呈现以下组件并产生对应的客户端状态：

- **界面元素**：右下角圆形触发按钮（`#ga-toggle-btn`）、可拖拽控制面板（`#ga-control-panel`）、虚拟光标（`#gui-agent-cursor`）与执行时边缘动效（`#ga-screen-effect`）。
- **快捷键**：`Ctrl+Shift+A` 切换控制面板显示状态；`Escape` 在面板打开时关闭面板。
- **DOM 观察器**：`DOMParser` 在 `document.body` 上注册一个 `MutationObserver`（节流间隔 5000 ms）用于更新可交互元素索引。
- **浏览器存储**：
  - `localStorage` 键 `gui_agent`：保存面板位置、主题、指令历史与跨页待续步骤。
  - `sessionStorage` 键 `ga_panel_*`（`ga_panel_visible`、`ga_panel_status`、`ga_panel_keep_alive`、`ga_panel_draft`、`ga_panel_scroll_top`）：用于在跨页导航期间保持面板状态。

## 关闭、调试与前端构建

### 完全关闭

将 `_config.yml` 中的 `gui_agent.enabled` 改为 `false`，重新运行 `bundle exec jekyll build`（或重启 `bundle exec jekyll serve`）。构建产物中不再包含 `gui-agent.min.js` 引用、首屏引导片段以及 GUI Agent 样式。

### 浏览器控制台调试

启用状态下可在浏览器 DevTools 控制台执行：

```js
// 查看配置与运行实例
window.GUIAgentConfig
window.GUIAgent.instance

// 控制面板显隐或销毁当前实例
window.GUIAgent.show()
window.GUIAgent.hide()
window.GUIAgent.toggle()
window.GUIAgent.instance.destroy()

// 查看内部日志
window.GUIAgent.instance.logger.getLogs()

// 清理本地缓存状态
localStorage.removeItem('gui_agent')
Object.keys(sessionStorage).filter(k => k.startsWith('ga_panel_')).forEach(k => sessionStorage.removeItem(k))
```

### 重新打包前端脚本

修改 `assets/js/gui-agent/` 下的源码后，需要重新生成压缩产物 `assets/js/gui-agent.min.js` 并一并提交：

```shell
npm install
npm run build:gui-agent
```

### 自动化检查

运行仓库测试，校验单次加载入口、关闭态零注入以及运行时防重复初始化逻辑：

```shell
python -m unittest discover -s tests -v
```
