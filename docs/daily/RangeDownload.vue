<script setup>
import { computed, ref, shallowRef, watch } from 'vue'
import { data } from './archive.data.js'
import { mergeIssues, markdown } from './markdown.mjs'

const props = defineProps({ issue: { type: Object, required: true } })
const loaders = import.meta.glob('../../data/daily/*.json', { import: 'default' })
const from = ref('')
const to = ref('')
const status = ref('')
const result = shallowRef(null)
const latest = data.dates[0].date
const earliest = data.dates.at(-1).date

function preset(days, end = latest) {
  const start = new Date(end + 'T00:00:00Z')
  start.setUTCDate(start.getUTCDate() - days + 1)
  from.value = days ? start.toISOString().slice(0, 10) : earliest
  to.value = end
}
preset(7, props.issue.date)

const selected = computed(() => data.dates.filter(({date}) => date >= from.value && date <= to.value))
watch([from, to], async ([start, end], _, onCleanup) => {
  result.value = null
  if (!start || !end) { status.value = '请补全起止日期。'; return }
  if (start > end) { status.value = '开始日期不能晚于结束日期。'; return }
  if (!selected.value.length) { status.value = '这段时间没有日报，请换一个日期范围。'; return }
  let cancelled = false
  onCleanup(() => { cancelled = true })
  status.value = '正在整理所选日报…'
  try {
    const issues = await Promise.all(selected.value.map(({date}) =>
      date === props.issue.date ? props.issue : loaders['../../data/daily/'+date+'.json']()))
    if (cancelled) return
    result.value = mergeIssues(issues, start, end)
    status.value = ''
  } catch {
    if (!cancelled) status.value = '部分日报未能加载，请刷新后重试。'
  }
}, { immediate:true })

function download() {
  if (!result.value) return
  const blob = new Blob([markdown(result.value)], {type:'text/markdown;charset=utf-8'})
  const link = document.createElement('a')
  link.href = URL.createObjectURL(blob)
  link.download = 'RUA-Atlas-'+result.value.from+'_to_'+result.value.to+'.md'
  document.body.appendChild(link)
  link.click()
  link.remove()
  setTimeout(() => URL.revokeObjectURL(link.href), 30000)
}
</script>

<template>
  <section class="range" aria-label="日报合并下载">
    <div class="presets">
      <span>按日报发布日期选择，包含起止两天</span>
      <button type="button" @click="preset(7)">近 7 天</button>
      <button type="button" @click="preset(30)">近 30 天</button>
      <button type="button" @click="preset(0)">全部</button>
    </div>
    <div class="fields">
      <label>开始日期<input type="date" v-model="from" required /></label>
      <label>结束日期<input type="date" v-model="to" required /></label>
      <button type="button" class="save" :disabled="!result" @click="download">合并下载 Markdown</button>
    </div>
    <div role="status" aria-live="polite">
      <template v-if="result">
        <strong>{{ result.count }} 期 · 去重后 {{ result.items.length }} 篇</strong>
        <span> · 合并重复条目 {{ result.removed }} 条</span>
      </template>
      <span v-else>{{ status }}</span>
    </div>
    <small>按 arXiv 编号去重，保留所选期次中版本号最高的一版。{{ data.dates.length === 1 ? '目前仅有 '+latest+' 一期。' : '未出刊的日期自动跳过。' }}</small>
  </section>
</template>

<style scoped>
.range{font-size:14px;line-height:1.65;color:var(--vp-c-text-2);padding:0 0 19px}
.presets,.fields,label{display:flex;align-items:center;flex-wrap:wrap;gap:8px 16px}
.presets button{color:var(--vp-c-brand-1);font-weight:600;padding:6px 0}
.presets button:hover{text-decoration:underline}
.fields{margin:10px 0 14px;gap:12px 20px}
label{color:var(--vp-c-text-1);gap:9px;min-width:0}
input{display:block;appearance:auto;font:inherit;background:var(--vp-c-bg);border:1px solid var(--vp-c-divider);border-radius:6px;padding:8px 10px;min-height:44px;min-width:0}
input:focus-visible{outline:2px solid var(--vp-c-brand-1)}
.save{background:var(--vp-button-brand-bg);color:var(--vp-button-brand-text);font-weight:600;padding:9px 18px;min-height:44px;border-radius:7px}
.save:hover:enabled{background:var(--vp-button-brand-hover-bg)}
.save:disabled{opacity:.48;cursor:not-allowed}
strong{color:var(--vp-c-text-1)}
small{display:block;font-size:13px;margin-top:3px}
@media(max-width:800px){
  .presets span,.save{width:100%}
  .presets{gap:0 21px}
  .fields{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
  .fields label{gap:4px}
  input{width:100%;padding:7px 5px;font-size:14px}
  .save{grid-column:1/-1}
}
@media(max-width:370px){.fields{display:flex}label{width:100%}}
</style>
