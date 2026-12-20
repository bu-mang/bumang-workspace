const test = require('node:test')
const assert = require('node:assert/strict')
const { spawnSync } = require('node:child_process')
const run = rows => spawnSync(process.execPath, [require.resolve('../compare.cjs')], {
  input: JSON.stringify(rows), encoding: 'utf8'
})
const row = (id, baseline, candidate, critical = false) => ({ id, baseline, candidate, critical })

test('같은 평균에서 회귀와 개선을 따로 보고한다', () => {
  const r = run([row('A', true, false), row('B', false, true)])
  assert.equal(r.status, 1)
  const report = JSON.parse(r.stdout)
  assert.deepEqual(report.regressions, ['A'])
  assert.deepEqual(report.improvements, ['B'])
})
test('미실행은 분모에서 제외하고 차단한다', () => {
  const r = run([row('A', true, null), row('B', true, true)])
  assert.equal(r.status, 1)
  assert.equal(JSON.parse(r.stdout).paired, 1)
})
test('기존에도 실패한 필수 항목은 차단한다', () => {
  assert.equal(run([row('A', false, false, true)]).status, 1)
})
test('개선만 있는 비교는 통과한다', () => {
  assert.equal(run([row('A', false, true, true)]).status, 0)
})
test('빈 입력, 중복 ID, 잘못된 판정을 거부한다', () => {
  const a = row('A', true, true)
  for (const data of [[], [a, a], [row('B', 1, true)]]) assert.equal(run(data).status, 2)
})
