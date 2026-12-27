import { readFileSync, writeFileSync } from 'node:fs'
import path from 'node:path/posix'
import MarkdownIt from 'markdown-it'
import { mountLab } from '../docs/.vitepress/lab.mjs'
const read = p => readFileSync(p,'utf8')
const pages = JSON.parse(read('data/pages.json'))
const papers = JSON.parse(read('data/papers.json'))
const md = new MarkdownIt({html:false})
let current
md.renderer.rules.link_open = (tokens, i, opts, env, self) => {
  const t = tokens[i], href = t.attrGet('href')
  if (href.endsWith('.md') && !href.includes('://')) {
    t.attrSet('href', '#'+path.join(path.dirname(current),href.slice(0,-3)))
  } else {
    t.attrSet('target','_blank')
    t.attrSet('rel','noopener noreferrer')
  }
  return self.renderToken(tokens,i,opts)
}
const docs = pages.map(([title,id]) => {
  current=id
  const body = md.render(read('docs/'+id+'.md'))
  return {id,title,body}
})
const payload = JSON.stringify({docs,papers}).replaceAll('<','\\u003c')
const html = read('tools/reader.html').replace('/*PAYLOAD*/',()=> 'const library='+payload+';')
  .replace('/*LAB*/',()=>mountLab.toString())
writeFileSync('RUA-Atlas.html',html)
console.log('Offline reader:',docs.length,'chapters,',papers.length,'papers')
