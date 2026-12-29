import MarkdownLink from './MarkdownLink.vue'
import DefaultTheme from 'vitepress/theme'
import { h, ref, onMounted, defineComponent } from 'vue'
import { useData } from 'vitepress'
import { mountLab } from '../lab.mjs'

const Lab = defineComponent({
  setup() {
    const host = ref(null)
    onMounted(() => mountLab(host.value))
    return () => h('div', {ref: host})
  }
})
export default {
  extends: DefaultTheme,
  Layout: defineComponent({
    setup() {
      const {page} = useData()
      return () => h(DefaultTheme.Layout, null, {
        'doc-before': () => {
          if (page.value.relativePath === 'results/index.md') return h(Lab)
          if (page.value.relativePath === 'reference/radar.md') {
            return h(MarkdownLink, {
              class:'weekly', file:'/reference/weekly.md', label:'下载本期周报 Markdown',
              filename:'RUA-Atlas-Weekly-'+page.value.frontmatter.reportEnd+'.md'
            })
          }
          return null
        }
      })
    }
  })
}
