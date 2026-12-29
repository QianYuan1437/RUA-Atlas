import test from 'node:test'
import assert from 'node:assert/strict'
import { mergeIssues, markdown, weeklyMarkdown } from '../docs/daily/markdown.mjs'

const paper = (id, fields={}) => ({
  id, title:'Robot control', author:'Example', topic:'控制', published:'2026-12-25',
  question:'如何测试？', ...fields
})
const editions = [
  {date:'2026-12-29', items:[paper('2612.12345v10'),paper('2612.98765v1')]},
  {date:'2026-12-31', items:[paper('2612.12345v2',{body:'旧版说明'})]},
  {date:'2027-01-01', items:[paper('2612.12345v3'),paper('2612.98765v1',{code:'https://github.com/test/demo'})]}
]

test('includes both ends and counts gaps, repeated versions and revisions correctly', () => {
  const merged = mergeIssues(editions,'2026-12-29','2027-01-01')
  assert.equal(merged.count,3)
  assert.equal(merged.removed,3)
  assert.equal(merged.items.length,2)
  assert.deepEqual(merged.items[0].sources,['2027-01-01','2026-12-31','2026-12-29'])
  assert.equal(merged.items[0].id,'2612.12345v10')
  assert.equal(merged.items[0].body,undefined)
  assert.equal(merged.items[1].code,'https://github.com/test/demo')
  const md = markdown(merged)
  assert.equal(md.match(/arxiv\.org\/abs\/2612.12345/g).length,1)
  assert.equal(md.match(/给阅读助手的可选提示/g).length,1)
  assert.match(md,/daily\/2026-12-31\.html/)
  assert.equal(editions[0].items[0].sources,undefined)
})

test('ignores versions outside the range and handles one date or no editions', () => {
  const merged = mergeIssues(editions,'2026-12-30','2027-01-01')
  assert.equal(merged.items[0].id,'2612.12345v3')
  assert.equal(mergeIssues(editions,'2026-12-29','2026-12-29').items.length,2)
  assert.equal(mergeIssues(editions,'2026-12-30','2026-12-30').count,0)
  assert.equal(mergeIssues(editions,'2027-01-01','2026-12-29').count,0)
})

test('keeps publication titles as text and preserves links from the same version', () => {
  const row = paper('2612.12345v1',{title:'[demo](url) <tag>',project:'https://demo.github.io/'})
  const md = markdown(mergeIssues([
    {date:'2026-12-25',items:[row]}, {date:'2026-12-26',items:[paper(row.id,{title:row.title})]}
  ],'2026-12-25','2026-12-26'))
  assert.ok(md.includes('\\[demo\\](url) &lt;tag&gt;'))
  assert.ok(md.includes('[项目页](https://demo.github.io/)'))
})

test('exports weekly coverage, categories, revision history and fixed-version PDFs', () => {
  const md = weeklyMarkdown('# 研究追踪\r\n\r\n**2026-12-15 至 2026-12-28 · UTC**\r\n## 已收录论文的新版本 · 1\r\n- [v1 → 2612.12345v2](https://arxiv.org/abs/2612.12345v2)\r\n## 摘要命中 · 0')
  assert.ok(md.startsWith('# 机器人研究追踪周报 · 2026-12-28'))
  assert.ok(md.includes('v1 → 2612.12345v2'))
  assert.ok(md.includes('[PDF](https://arxiv.org/pdf/2612.12345v2)'))
  assert.ok(md.includes('## 摘要命中 · 0'))
  assert.throws(() => weeklyMarkdown(''))
})
