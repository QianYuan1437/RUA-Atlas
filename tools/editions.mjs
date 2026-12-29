import { base, markdown, weeklyEnd, weeklyMarkdown } from '../docs/daily/markdown.mjs'
import { readFileSync, readdirSync, writeFileSync } from 'node:fs'
import { fileURLToPath } from 'node:url'
import { join } from 'node:path'

const dir = fileURLToPath(new URL('../data/daily/', import.meta.url))

const clean = x => typeof x === 'string' && x.trim() && x.length < 1800 && !/[\x00-\x08\x0B\x0C\x0E-\x1F]/.test(x)
export function readIssues() {
  return readdirSync(dir).filter(f => /^\d{4}-\d\d-\d\d\.json$/.test(f)).sort().reverse().map(f => {
    const issue = JSON.parse(readFileSync(join(dir,f), 'utf8'))
    const { date, items, headline, intro } = issue
    if (!Array.isArray(items) || date+'.json' !== f || !items?.length || items.length>5 || (headline && ![headline,intro].every(clean)))
      throw Error('Invalid issue '+f)
    for (const p of items) {
      if (!/^\d{4}\.\d{4,5}v\d+$/.test(p.id) || !/^\d{4}-\d\d-\d\d$/.test(p.published)
        || ![p.title,p.author,p.topic,p.question].every(clean)
        || ('excerpt' in p && !clean(p.excerpt))
        || (headline && ![p.heading,p.body].every(clean))
        || (p.code && !/^https:\/\/github\.com\/[\w.-]+\/[\w.-]+\/?$/.test(p.code))
        || (p.project && !/^https:\/\/[\w.-]+\.github\.io[\/\w.-]*$/.test(p.project) && p.project !== 'https://blog.yanghai.xyz/RoboNCAP-Project/'))
        throw Error('Invalid entry '+f+' '+p.id)
    }
    return issue
  })
}
export function title(issue) {
  return issue.headline || [...new Set(issue.items.map(x => x.topic))].slice(0,3).join('、')+'新论文'
}
const esc = s => s.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;')

const report = readFileSync(new URL('../docs/reference/radar.md', import.meta.url), 'utf8')
export const reportEnd = weeklyEnd(report)

export function feed(outDir) {
  writeFileSync(join(outDir,'reference','weekly.md'), weeklyMarkdown(report), 'utf8')
  const issues = readIssues()
  for (const issue of issues) {
    writeFileSync(join(outDir,'daily',issue.date+'.md'),markdown(issue),'utf8')
  }
  const entries = issues.slice(0,30).map(issue => {
    const url = base+issue.date+'.html'
    const body = [issue.intro,...issue.items.map(p => [p.heading || p.title,p.body,p.question,'https://arxiv.org/abs/'+p.id].filter(Boolean).join(' '))].filter(Boolean).join('\n\n')
    return '<item><title>'+esc(issue.date+' · '+title(issue))+'</title><link>'+url+'</link><guid>'+url+
      '</guid><pubDate>'+new Date(issue.date+'T00:00:00+08:00').toUTCString()+'</pubDate><description>'+
      esc(body)+'</description></item>'
  })
  writeFileSync(join(outDir,'daily/feed.xml'),'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>RUA Atlas · 机器人前沿日报</title><link>'+base+'</link><description>机器人论文与项目选读</description><language>zh-CN</language>'+entries.join('\n')+'</channel></rss>')
}
