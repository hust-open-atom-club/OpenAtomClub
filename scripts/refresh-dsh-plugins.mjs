#!/usr/bin/env node
/**
 * 用 npm registry 的数据刷新 assets/dsh-plugins/plugins.jsonl 里的插件版本。
 *
 * 只处理「恰好一个版本、且来源是 npm」的插件：用 registry 的 dist-tags.latest
 * 比对，若更新则替换为最新版本，发布时间和 engines.dsh 一并跟随该版本。
 * 多个版本、Git 来源的插件保持人工维护，脚本只提示跳过。
 * 任一插件出错时整体不写文件并以 1 退出，避免出现半更新的清单。
 *
 * 用法：
 *   node scripts/refresh-dsh-plugins.mjs            改写 plugins.jsonl
 *   node scripts/refresh-dsh-plugins.mjs --dry-run  只打印将要做的改动
 *
 * 刷新后记得运行 node scripts/build-dsh-index.mjs 重新生成 index.json。
 */

import { readFileSync, writeFileSync } from 'node:fs'
import { dirname, join, relative } from 'node:path'
import { fileURLToPath } from 'node:url'
import { compareSemver, isSemver } from './lib/semver.mjs'

const repoRoot = join(dirname(fileURLToPath(import.meta.url)), '..')
const sourcePath = join(repoRoot, 'assets/dsh-plugins/plugins.jsonl')
const dryRun = process.argv.includes('--dry-run')

const REGISTRY = 'https://registry.npmjs.org/'
const REQUEST_TIMEOUT_MS = 20000
const MAX_ATTEMPTS = 3

const updates = []
const unchanged = []
const skipped = []
const failures = []

async function fetchJson(url) {
  let lastError
  for (let attempt = 1; attempt <= MAX_ATTEMPTS; attempt += 1) {
    try {
      const response = await fetch(url, {
        headers: { accept: 'application/json' },
        signal: AbortSignal.timeout(REQUEST_TIMEOUT_MS)
      })
      if (!response.ok) throw new Error(`HTTP ${response.status}`)
      return await response.json()
    } catch (error) {
      lastError = error
      if (attempt < MAX_ATTEMPTS) await new Promise((resolve) => setTimeout(resolve, attempt * 1000))
    }
  }
  throw lastError
}

/** 从 registry 文档里读出最新版本；不能安全升级时返回 error。 */
function readLatest(doc, name) {
  const latest = doc['dist-tags']?.latest
  if (!isSemver(latest)) return { error: `registry 文档没有合法的 dist-tags.latest` }
  const meta = doc.versions?.[latest]
  if (!meta) return { error: `${latest} 不在 registry 文档的 versions 里` }
  if (!meta.dsh?.bundle) return { error: `${latest} 没有声明 dsh.bundle，不能作为组合包安装` }
  const publishedAt = Date.parse(doc.time?.[latest] ?? '')
  if (!Number.isInteger(publishedAt) || publishedAt <= 0) return { error: `${latest} 缺少发布时间` }
  const engines = {}
  if (typeof meta.engines?.dsh === 'string' && meta.engines.dsh.trim() !== '') engines.dsh = meta.engines.dsh
  return { latest, publishTimestamp: Math.floor(publishedAt / 1000), engines }
}

function report() {
  if (updates.length > 0) {
    console.log(`${dryRun ? '将要更新' : '已更新'} ${updates.length} 个插件：`)
    for (const update of updates) console.log(`  - ${update}`)
  } else {
    console.log(`插件版本已是最新（${unchanged.length} 个）`)
  }
  if (skipped.length > 0) {
    console.log(`跳过 ${skipped.length} 个（保持人工维护）：`)
    for (const entry of skipped) console.log(`  - ${entry}`)
  }
}

const text = readFileSync(sourcePath, 'utf8')
const lines = text.split(/\r?\n/)
const output = []

for (const [index, raw] of lines.entries()) {
  const trimmed = raw.trim()
  if (trimmed === '' || trimmed.startsWith('#')) {
    output.push(raw)
    continue
  }

  let record
  try {
    record = JSON.parse(trimmed)
  } catch (error) {
    failures.push(`plugins.jsonl 第 ${index + 1} 行不是合法 JSON：${error.message}`)
    output.push(raw)
    continue
  }

  if (record.index) {
    output.push(raw)
    continue
  }

  const name = record.name
  const versions = Array.isArray(record.versions) ? record.versions : []
  if (versions.length !== 1 || versions[0]?.source?.type !== 'npm') {
    skipped.push(`${name}：不是单个 npm 版本`)
    output.push(raw)
    continue
  }

  const current = versions[0]
  if (!isSemver(current.version)) {
    failures.push(`${name}：当前版本 ${current.version} 不是合法 SemVer`)
    output.push(raw)
    continue
  }

  let doc
  try {
    doc = await fetchJson(REGISTRY + encodeURIComponent(name))
  } catch (error) {
    failures.push(`${name}：读取 npm registry 失败（${error.message}）`)
    output.push(raw)
    continue
  }

  const result = readLatest(doc, name)
  if (result.error) {
    failures.push(`${name}：${result.error}`)
    output.push(raw)
    continue
  }

  if (compareSemver(result.latest, current.version) <= 0) {
    unchanged.push(name)
    output.push(raw)
    continue
  }

  const source = { type: 'npm' }
  if (typeof current.source.registry === 'string') source.registry = current.source.registry
  const nextVersion = { version: result.latest, publishTimestamp: result.publishTimestamp, source }
  if (result.engines.dsh) nextVersion.engines = result.engines
  record.versions = [nextVersion]
  updates.push(`${name}：${current.version} → ${result.latest}`)

  // 用 JSON.stringify 重排这一行，保持其余字段和顺序不变。
  output.push(JSON.stringify(record))
}

if (failures.length > 0) {
  console.error(`刷新失败，没有写入任何改动（${failures.length} 个问题）：`)
  for (const failure of failures) console.error(`  - ${failure}`)
  process.exit(1)
}

report()

if (updates.length === 0 || dryRun) {
  if (dryRun && updates.length > 0) console.log('（--dry-run：没有写入文件）')
  process.exit(0)
}

writeFileSync(sourcePath, output.join('\n'))
console.log(`已写入 ${relative(repoRoot, sourcePath)}，接着运行 node scripts/build-dsh-index.mjs 重新生成 index.json`)
