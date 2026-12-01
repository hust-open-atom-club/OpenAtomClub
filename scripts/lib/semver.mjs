/**
 * SemVer 2.0.0 的校验与优先级比较，生成脚本和刷新脚本共用。
 * 只比较优先级，忽略 build metadata。
 */

export const SEMVER = /^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)(?:-([0-9A-Za-z.-]+))?(?:\+[0-9A-Za-z.-]+)?$/

/** 是否为精确的 SemVer 版本号（不含范围）。 */
export function isSemver(value) {
  return typeof value === 'string' && SEMVER.test(value)
}

/** 按 SemVer 优先级比较两个版本号：a > b 返回正数，a < b 返回负数。 */
export function compareSemver(a, b) {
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
