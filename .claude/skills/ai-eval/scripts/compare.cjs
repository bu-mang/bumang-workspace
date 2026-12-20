const { readFileSync } = require('node:fs')

function compare(rows) {
  const invalid = () => { throw new Error('비어 있지 않은 배열, 고유한 ID, 두 판정과 critical 여부가 필요합니다.') }
  if (!Array.isArray(rows) || !rows.length) invalid()
  const seen = new Set()
  const r = { total: rows.length, paired: 0, baselinePass: 0, candidatePass: 0,
    regressions: [], improvements: [], requiredFailures: [], incomplete: [] }
  for (const row of rows) {
    if (!row || typeof row.id !== 'string' || !row.id.trim() || seen.has(row.id.trim()) ||
        typeof row.critical !== 'boolean' ||
        ![row.baseline, row.candidate].every(v => v === null || typeof v === 'boolean')) invalid()
    const { id, baseline, candidate, critical } = row
    seen.add(id.trim())
    if (critical && candidate === false) r.requiredFailures.push(id)
    if (baseline === null || candidate === null) {
      r.incomplete.push(id)
      continue
    }
    r.paired++
    if (baseline) r.baselinePass++
    if (candidate) r.candidatePass++
    if (baseline && !candidate) r.regressions.push(id)
    if (!baseline && candidate) r.improvements.push(id)
  }
  return r
}

if (require.main === module) {
  try {
    const result = compare(JSON.parse(readFileSync(0, 'utf8')))
    console.log(JSON.stringify(result, null, 2))
    if (result.regressions.length || result.requiredFailures.length || result.incomplete.length) process.exitCode = 1
  } catch {
    console.error('평가 JSON과 필수 필드, 중복 ID를 확인하세요.')
    process.exitCode = 2
  }
}
module.exports = compare
