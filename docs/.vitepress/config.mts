import { defineConfig } from 'vitepress'
import pages from '../../data/pages.json'

const items = pages.map(([text, id]) => ({text, link:id==='index' ? '/' : '/' + id}))
export default defineConfig({
  lang: 'zh-CN',
  title: 'RUA Atlas',
  description: '机器人智能体研究手册',
  base: process.env.VITEPRESS_BASE || '/',
  themeConfig: {
    nav: [items[0], items[2], items[7], items[9], items[10]],
    socialLinks: [{icon:'github',link:'https://github.com/QianYuan1437/RUA-Atlas'}],
    sidebar: [
      { text:'开始阅读',items:items.slice(0,3) },
      { text:'论文与源码',items:items.slice(3,6) },
      { text:'核验与跟进',items:items.slice(6) }
    ],
    search: { provider:'local', options:{locales:{root:{translations:{button:{buttonText:'搜索手册',buttonAriaLabel:'搜索手册'}}}}} },
    outline:{level:2,label:'本页目录'},
    docFooter:{prev:'上一篇',next:'下一篇'}
  }
})
