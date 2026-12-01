#!/usr/bin/env node
/**
 * 从 assets/dsh-plugins/plugins.jsonl 生成 DSH 插件索引 assets/dsh-plugins/index.json。
 *
 * JSONL 一行一条记录：第一条是索引头（{ "index": { ... } }），其余每条是一个插件。
 * 空行和以 # 开头的行会被忽略，方便写注释。
 *
 * 用法：
 *   node scripts/build-dsh-index.mjs           生成 index.json
 *   node scripts/build-dsh-index.mjs --check   只校验两者是否一致（CI 用）
 *
 * 索引格式见 https://github.com/hust-open-atom-club/OpenAtomClub/blob/master/assets/dsh-plugins/README.md
 */

import { readFileSync, writeFileSync } from 'node:fs'
import { dirname, join, relative } from 'node:path'
import { fileURLToPath } from 'node:url'

const repoRoot = join(dirname(fileURLToPath(import.meta.url)), '..')
const sourcePath = join(repoRoot, 'assets/dsh-plugins/plugins.jsonl')
const outputPath = join(repoRoot, 'assets/dsh-plugins/index.json')
const checkOnly = process.argv.includes('--check')

const SEMVER = /^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)(?:-([0-9A-Za-z.-]+))?(?:\+[0-9A-Za-z.-]+)?$/
const COMMIT = /^[0-9a-f]{40}$/

const problems = []
const complain = (line, message) => problems.push(`plugins.jsonl 第 ${line} 行：${message}`)

const isObject = (value) => typeof value === 'object' && value !== null && !Array.isArray(value)

function isLocalizedText(value) {
  if (typeof value === 'string') return value.trim().length > 0
  if (!isObject(value)) return false
  if (typeof value.en !== 'string' || value.en.trim() === '') return false
  return Object.values(value).every((text) => typeof text === 'string' && text.trim() !== '')
}

function isHttpUrl(value, { allowHash = true } = {}) {
  if (typeof value !== 'string') return false
  let url
  try {
    url = new URL(value)
  } catch {
    return false
  }
  if (url.protocol !== 'http:' && url.protocol !== 'https:') return false
  if (url.username || url.password) return false
  if (url.search) return false
  if (!allowHash && url.hash) return false
  return true
}

function compareSemver(a, b) {
  const pa = SEMVER.exec(a)
  const pb = SEMVER.exec(b)
  for (let i = 1; i <= 3; i += 1) {
    const diff = Number(pa[i]) - Number(pb[i])
    if (diff !== 0) return diff
  }
  if (!pa[4] && !pb[4]) return 0
  if (!pa[4]) return 1
  if (!pb[4]) return -1
  const left = pa[4].split('.')
  const right = pb[4].split('.')
  for (let i = 0; i < Math.max(left.length, right.length); i += 1) {
    if (left[i] === undefined) return -1
    if (right[i] === undefined) return 1
    const leftNumeric = /^\d+$/.test(left[i])
    const rightNumeric = /^\d+$/.test(right[i])
    if (leftNumeric && rightNumeric) {
      const diff = Number(left[i]) - Number(right[i])
      if (diff !== 0) return diff
    } else if (leftNumeric) {
      // 纯数字标识的优先级低于含字母的标识。
      return -1
    } else if (rightNumeric) {
      return 1
    } else if (left[i] !== right[i]) {
      return left[i] < right[i] ? -1 : 1
    }
  }
  return 0
}

function readRecords() {
  const text = readFileSync(sourcePath, 'utf8')
  const records = []
  text.split(/\r?\n/).forEach((raw, index) => {
    const line = raw.trim()
    if (line === '' || line.startsWith('#')) return
    try {
      records.push({ line: index + 1, value: JSON.parse(line) })
    } catch (error) {
      complain(index + 1, `不是合法的 JSON（${error.message}）`)
    }
  })
  return records
}

function normalizeDeclarations(raw, line, field) {
  if (raw === undefined || raw === null) return {}
  if (!isObject(raw)) {
    complain(line, `${field} 必须是对象`)
    return {}
  }
  const result = {}
  for (const [id, declaration] of Object.entries(raw)) {
    if (!isObject(declaration) || !isLocalizedText(declaration.title)) {
      complain(line, `${field}.${id} 缺少合法的 title`)
      continue
    }
    if (field === 'metadata.sortKeys') {
      if (declaration.order !== 'asc' && declaration.order !== 'desc') {
        complain(line, `${field}.${id}.order 必须是 asc 或 desc`)
        continue
      }
      result[id] = { title: declaration.title, order: declaration.order }
    } else {
      result[id] = { title: declaration.title }
    }
  }
  return result
}

function normalizeIndexHeader(record, declared) {
  const { line, value } = record
  if (!isObject(value) || !isObject(value.index)) {
    complain(line, '第一条记录必须是索引头，形如 {"index": {...}}')
    return undefined
  }
  const header = value.index
  if (header.format !== 1) complain(line, '索引头的 format 必须是 1')
  if (!isLocalizedText(header.title)) complain(line, '索引头的 title 必须是字符串或带 en 的语言文本对象')
  if (header.description !== undefined && !isLocalizedText(header.description)) {
    complain(line, '索引头的 description 必须是字符串或带 en 的语言文本对象')
  }
  const metadata = isObject(header.metadata) ? header.metadata : {}
  if (header.metadata !== undefined && !isObject(header.metadata)) complain(line, '索引头的 metadata 必须是对象')
  declared.categories = normalizeDeclarations(metadata.categories, line, 'metadata.categories')
  declared.labels = normalizeDeclarations(metadata.labels, line, 'metadata.labels')
  declared.sortKeys = normalizeDeclarations(metadata.sortKeys, line, 'metadata.sortKeys')
  const index = { format: 1, title: header.title }
  if (header.description !== undefined) index.description = header.description
  index.metadata = { categories: declared.categories, labels: declared.labels, sortKeys: declared.sortKeys }
  return index
}

function normalizeVersion(raw, line, pluginName) {
  if (!isObject(raw)) {
    complain(line, `插件 ${pluginName} 的版本条目必须是对象`)
    return undefined
  }
  const { version, publishTimestamp, source, engines } = raw
  if (typeof version !== 'string' || !SEMVER.test(version)) {
    complain(line, `插件 ${pluginName} 的 version 必须是精确 SemVer，例如 1.2.3`)
    return undefined
  }
  if (!Number.isInteger(publishTimestamp) || publishTimestamp <= 0) {
    complain(line, `插件 ${pluginName} 的 ${version} 缺少整数 publishTimestamp（Unix 秒）`)
    return undefined
  }
  if (!isObject(source)) {
    complain(line, `插件 ${pluginName} 的 ${version} 缺少 source`)
    return undefined
  }
  let normalizedSource
  if (source.type === 'npm') {
    normalizedSource = { type: 'npm' }
    if (source.registry !== undefined) {
      if (!isHttpUrl(source.registry, { allowHash: false })) {
        complain(line, `插件 ${pluginName} 的 ${version} registry 必须是 http(s) URL`)
        return undefined
      }
      normalizedSource.registry = source.registry
    }
  } else if (source.type === 'git') {
    if (!isHttpUrl(source.url, { allowHash: false })) {
      complain(line, `插件 ${pluginName} 的 ${version} git source.url 必须是 http(s) URL`)
      return undefined
    }
    if (typeof source.commit !== 'string' || !COMMIT.test(source.commit)) {
      complain(line, `插件 ${pluginName} 的 ${version} git source.commit 必须是 40 位小写十六进制 SHA`)
      return undefined
    }
    normalizedSource = { type: 'git', url: source.url, commit: source.commit }
    if (source.path !== undefined) {
      if (typeof source.path !== 'string' || source.path === '' || source.path.startsWith('/') || source.path.split('/').includes('..')) {
        complain(line, `插件 ${pluginName} 的 ${version} git source.path 必须是相对的 POSIX 目录`)
        return undefined
      }
      normalizedSource.path = source.path
    }
  } else {
    complain(line, `插件 ${pluginName} 的 ${version} source.type 只能是 npm 或 git`)
    return undefined
  }
  const normalized = { version, publishTimestamp, source: normalizedSource, engines: {} }
  if (engines !== undefined) {
    if (!isObject(engines)) {
      complain(line, `插件 ${pluginName} 的 ${version} engines 必须是对象`)
      return undefined
    }
    if (engines.dsh !== undefined) {
      if (typeof engines.dsh !== 'string' || engines.dsh.trim() === '') {
        complain(line, `插件 ${pluginName} 的 ${version} engines.dsh 必须是 SemVer 范围字符串`)
        return undefined
      }
      normalized.engines.dsh = engines.dsh
    }
  }
  return normalized
}

function normalizePlugin(record, declared, seenNames) {
  const { line, value } = record
  if (!isObject(value) || 'index' in value) {
    complain(line, '插件记录必须是 JSON 对象')
    return undefined
  }
  const { name } = value
  if (typeof name !== 'string' || name.trim() === '') {
    complain(line, '插件缺少 name')
    return undefined
  }
  if (seenNames.has(name)) {
    complain(line, `插件 ${name} 与前面的记录重名`)
    return undefined
  }
  seenNames.add(name)

  for (const field of ['title', 'description']) {
    if (value[field] !== undefined && !isLocalizedText(value[field])) {
      complain(line, `插件 ${name} 的 ${field} 必须是字符串或带 en 的语言文本对象`)
    }
  }
  if (value.author !== undefined && typeof value.author !== 'string') complain(line, `插件 ${name} 的 author 必须是字符串`)
  if (value.homepage !== undefined && !isHttpUrl(value.homepage)) complain(line, `插件 ${name} 的 homepage 必须是 http(s) URL`)

  const plugin = { name }
  if (value.title !== undefined) plugin.title = value.title
  if (value.description !== undefined) plugin.description = value.description
  if (value.icon !== undefined) {
    if (typeof value.icon !== 'string' || value.icon.trim() === '') complain(line, `插件 ${name} 的 icon 必须是非空字符串`)
    else if (/^https?:/i.test(value.icon) && !isHttpUrl(value.icon, { allowHash: false })) complain(line, `插件 ${name} 的绝对 icon 必须是 http(s) URL`)
    else plugin.icon = value.icon
  }
  if (value.author !== undefined) plugin.author = value.author
  if (value.homepage !== undefined) plugin.homepage = value.homepage
  if (value.repository !== undefined) {
    if (!isObject(value.repository) || !isHttpUrl(value.repository.url, { allowHash: false })) {
      complain(line, `插件 ${name} 的 repository 必须是 { url: http(s) URL }`)
    } else {
      const repository = { url: value.repository.url }
      if (value.repository.directory !== undefined) {
        if (typeof value.repository.directory !== 'string' || value.repository.directory === '') {
          complain(line, `插件 ${name} 的 repository.directory 必须是非空字符串`)
        } else {
          repository.directory = value.repository.directory
        }
      }
      plugin.repository = repository
    }
  }

  const rawMetadata = value.metadata === undefined ? {} : value.metadata
  const metadata = { keywords: [], labels: [], sortKeys: {} }
  if (!isObject(rawMetadata)) {
    complain(line, `插件 ${name} 的 metadata 必须是对象`)
  } else {
    if (rawMetadata.category !== undefined) {
      if (typeof rawMetadata.category !== 'string' || !Object.hasOwn(declared.categories, rawMetadata.category)) {
        complain(line, `插件 ${name} 的 metadata.category 必须在索引头的 metadata.categories 里声明`)
      } else {
        metadata.category = rawMetadata.category
      }
    }
    if (rawMetadata.keywords !== undefined) {
      if (!Array.isArray(rawMetadata.keywords) || rawMetadata.keywords.some((k) => typeof k !== 'string')) {
        complain(line, `插件 ${name} 的 metadata.keywords 必须是字符串数组`)
      } else {
        metadata.keywords = rawMetadata.keywords
      }
    }
    if (rawMetadata.labels !== undefined) {
      if (!Array.isArray(rawMetadata.labels) || rawMetadata.labels.some((l) => typeof l !== 'string')) {
        complain(line, `插件 ${name} 的 metadata.labels 必须是字符串数组`)
      } else {
        metadata.labels = rawMetadata.labels.filter((label) => {
          if (!Object.hasOwn(declared.labels, label)) {
            complain(line, `插件 ${name} 的 label ${label} 未在索引头声明`)
            return false
          }
          return true
        })
      }
    }
    if (rawMetadata.sortKeys !== undefined) {
      if (!isObject(rawMetadata.sortKeys)) {
        complain(line, `插件 ${name} 的 metadata.sortKeys 必须是对象`)
      } else {
        for (const [key, sortValue] of Object.entries(rawMetadata.sortKeys)) {
          if (!Object.hasOwn(declared.sortKeys, key)) {
            complain(line, `插件 ${name} 的排序键 ${key} 未在索引头声明`)
            continue
          }
          if (sortValue === null) continue
          if (typeof sortValue !== 'number' || !Number.isFinite(sortValue)) {
            complain(line, `插件 ${name} 的排序键 ${key} 必须是有限数值或 null`)
            continue
          }
          metadata.sortKeys[key] = sortValue
        }
      }
    }
  }
  plugin.metadata = metadata

  if (!Array.isArray(value.versions) || value.versions.length === 0) {
    complain(line, `插件 ${name} 至少需要一个版本`)
    return undefined
  }
  const versions = value.versions.map((raw) => normalizeVersion(raw, line, name)).filter(Boolean)
  const seenVersions = new Set()
  for (const version of versions) {
    if (seenVersions.has(version.version)) complain(line, `插件 ${name} 的版本 ${version.version} 重复`)
    seenVersions.add(version.version)
  }
  versions.sort((a, b) => compareSemver(b.version, a.version))
  plugin.versions = versions
  return plugin
}

const records = readRecords()
if (records.length === 0) {
  console.error('plugins.jsonl 里没有任何记录')
  process.exit(1)
}

const declared = { categories: {}, labels: {}, sortKeys: {} }
const index = normalizeIndexHeader(records[0], declared)
const seenNames = new Set()
const plugins = records.slice(1).map((record) => normalizePlugin(record, declared, seenNames)).filter(Boolean)
if (index) index.plugins = plugins

if (problems.length > 0) {
  console.error(`插件索引有 ${problems.length} 个问题：`)
  for (const problem of problems) console.error(`  - ${problem}`)
  process.exit(1)
}

const serialized = JSON.stringify(index, null, 2) + '\n'

if (checkOnly) {
  let current = ''
  try {
    current = readFileSync(outputPath, 'utf8')
  } catch {
    console.error(`缺少 ${relative(repoRoot, outputPath)}，请运行 node scripts/build-dsh-index.mjs`)
    process.exit(1)
  }
  if (current !== serialized) {
    console.error(`${relative(repoRoot, outputPath)} 与 plugins.jsonl 不一致，请运行 node scripts/build-dsh-index.mjs 后提交`)
    process.exit(1)
  }
  console.log(`插件索引已是最新：${plugins.length} 个插件`)
  process.exit(0)
}

writeFileSync(outputPath, serialized)
console.log(`已生成 ${relative(repoRoot, outputPath)}：${plugins.length} 个插件，${plugins.reduce((sum, plugin) => sum + plugin.versions.length, 0)} 个版本`)
