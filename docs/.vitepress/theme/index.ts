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
        'doc-before': () => page.value.relativePath === 'results/index.md' ? h(Lab) : null
      })
    }
  })
}
