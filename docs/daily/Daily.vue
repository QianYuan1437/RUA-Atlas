<script setup>
import { computed, ref } from 'vue'
import { withBase, useRouter } from 'vitepress'
import { data } from './archive.data.js'
import MarkdownLink from '../.vitepress/theme/MarkdownLink.vue'
import RangeDownload from './RangeDownload.vue'

const showRange = ref(false)
const props = defineProps({edition:Object})
const router = useRouter()
const issue = computed(() => props.edition || data.latest)
const active = ref('')
const path = day => withBase('/daily/'+day+'.html')
const number = n => String(n+1).padStart(2,'0')
function navigate(event) {
  router.go(path(event.target.value))
}
</script>

<template>
<main class="paper">
  <header>
    <div class="cover">
      <div class="eyebrow">RUA ATLAS <span>/</span> DAILY</div>
      <h1>机器人前沿日报</h1>
      <div class="actions">
        <a :href="path(issue.date)" aria-label="本期固定链接">{{ issue.date }}</a>
        <span>{{ issue.headline ? '中文导读' : '自动选读' }} · {{ issue.items.length }} 篇</span>
        <a :href="withBase('/daily/feed.xml')" target="_blank">订阅 RSS ↗</a>
      </div>
    </div>
    <svg class="arm" viewBox="0 0 290 140" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6">
      <defs><pattern id="dots" width="12" height="12" patternUnits="userSpaceOnUse">
        <circle cx="3" cy="3" r=".85" fill="currentColor" stroke="none" opacity=".3"/>
      </pattern></defs>
      <path d="M0 0H290V140H0Z" fill="url(#dots)" stroke="none"/>
      <path d="M28 126H267M61 126V20M216 120V27" opacity=".4" stroke-dasharray="3 4"/>
      <path d="M137 103A76 76 0 0 0 27 35M217 69Q244 89 243 119" stroke-dasharray="4 4"/>
      <g stroke-width="2.5" stroke-linejoin="round" fill="var(--vp-c-bg)">
        <path d="M33 125L41 111H80L90 125Z"/>
        <path d="M52 100L104 22L124 36L71 112Z"/>
        <path d="M117 18L218 50L213 66L108 39Z"/>
        <circle cx="61" cy="102" r="16"/><circle cx="61" cy="102" r="6"/>
        <circle cx="114" cy="29" r="14"/><circle cx="114" cy="29" r="5"/>
        <circle cx="216" cy="58" r="10"/>
        <path d="M216 68V77M206 90V78H226V90" fill="none"/>
        <rect x="209" y="101" width="14" height="14" transform="rotate(28 216 108)" fill="currentColor"/>
      </g>
    </svg>
  </header>
  <div class="downloads">
    <div class="export">
      <MarkdownLink :file="'/daily/'+issue.date+'.md'" :filename="'RUA-Atlas-'+issue.date+'.md'" label="下载本期 Markdown" />
      <button type="button" class="toggle" aria-controls="download-range"
              :aria-expanded="showRange" @click="showRange = !showRange">
        按日期合并下载
        <svg width="15" height="15" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true">
          <path d="M3 6l5 5 5-5"/>
        </svg>
      </button>
      <span>含论文链接、阅读问题和可选提示词。</span>
    </div>
    <div id="download-range">
      <RangeDownload v-if="showRange" :key="issue.date" :issue="issue" />
    </div>
  </div>
  <div class="columns">
    <section>
      <div v-if="issue.headline" class="lead">
        <h2>{{ issue.headline }}</h2>
        <p>{{ issue.intro }}</p>
      </div>
      <article v-for="(p,i) in issue.items" :key="p.id" :id="'p-'+p.id.split('v')[0]">
        <div class="meta"><b>{{ number(i) }}　{{ p.topic }}</b> <span>{{ p.author }} 等 · {{ p.published }} 首发</span></div>
        <h3>{{ p.heading || p.title }}</h3>
        <p v-if="p.heading" class="original">{{ p.title }}</p>
        <p v-if="p.body">{{ p.body }}</p>
        <p v-else-if="p.excerpt" class="excerpt" lang="en">{{ p.excerpt }}</p>
        <div class="question"><strong>读论文时</strong>　{{ p.question }}</div>
        <div class="links">
          <a :href="'https://arxiv.org/abs/'+p.id" target="_blank" rel="noopener">arXiv ↗</a>
          <a :href="'https://arxiv.org/pdf/'+p.id" target="_blank" rel="noopener">PDF ↗</a>
          <a v-if="p.project" :href="p.project" target="_blank" rel="noopener noreferrer">项目 ↗</a>
          <a v-if="p.code" :href="p.code" target="_blank" rel="noopener noreferrer">代码 ↗</a>
          <a v-if="p.hf" :href="'https://huggingface.co/papers/'+p.id.split('v')[0]" target="_blank" rel="noopener">Hugging Face ↗</a>
        </div>
      </article>
    </section>
    <aside>
      <div class="sticky">
        <div class="row"><strong>往期日报</strong><a :href="withBase('/daily/')">最新一期</a></div>
        <select aria-label="按日期查看往期日报" :value="issue.date" @change="navigate">
          <option v-for="e in data.dates" :key="e.date" :value="e.date">{{ e.date }} · {{ e.title }}</option>
        </select>
        <nav aria-label="本期目录">
          <strong>本期目录</strong>
          <a v-for="(p,i) in issue.items" :key="p.id" :href="'#p-'+p.id.split('v')[0]"
            :class="{active:active === p.id}" @click="active=p.id">
            <small>{{ number(i) }}</small><span>{{ p.heading || p.title }}</span>
          </a>
        </nav>
        <details>
          <summary>选题与来源</summary>
          <p>从 <a href="https://arxiv.org/list/cs.RO/recent">arXiv 机器人分类</a> 近 300 条中筛选一周内首发论文，按论文编号去重，兼顾方向、开源入口与 <a href="https://huggingface.co/papers">Hugging Face</a> 收录情况。</p>
          <p>每日北京时间 13:35 计划检索，无新增时保留上期。首发日期按 UTC。自动选读提供阅读问题，首期保留已有的 AI 导读。下载仅获取静态文件，本站不会代你调用模型或发送给 Agent。</p>
        </details>
        <a :href="withBase('/reference/radar.html')">研究追踪周报 →</a>
      </div>
    </aside>
  </div>
</main>
</template>

<style scoped>
.paper{max-width:1136px;margin:auto;padding:0 40px 80px;overflow-wrap:anywhere;--ink:var(--vp-c-brand-1);--line:var(--vp-c-divider);--muted:var(--vp-c-text-2)}
a{color:var(--ink);font-weight:550;transition:color .18s}
a:hover{text-decoration:underline;text-underline-offset:4px}
header,.actions,.links,.row,.meta{display:flex;align-items:center;flex-wrap:wrap}
header,.row,.meta{justify-content:space-between}
header{border-bottom:2px solid var(--vp-c-text-1);padding:40px 0 29px}
.eyebrow,small,.actions a:first-child{font-family:var(--vp-font-family-mono)}
.eyebrow{font-weight:700;letter-spacing:.12em;color:var(--ink);font-size:13px}
.eyebrow span{opacity:.5;margin:0 5px}
h1{font-size:clamp(32px,4.4vw,51px);font-weight:800;line-height:1.32;letter-spacing:.015em;margin:8px 0 15px}
.downloads{border-bottom:1px solid var(--line)}
.export{display:flex;align-items:center;gap:12px 16px;padding:18px 0;font-size:14px;line-height:1.6;color:var(--muted)}
.toggle{display:inline-flex;white-space:nowrap;align-items:center;justify-content:center;gap:9px;color:var(--ink);border:1px solid var(--line);border-radius:7px;padding:9px 16px;min-height:44px;font-weight:600}
.toggle:hover,.toggle[aria-expanded=true]{border-color:var(--ink);background:var(--vp-c-brand-soft)}
.toggle[aria-expanded=true] svg{transform:rotate(180deg)}
.arm{width:29%;color:var(--ink)}
.actions,.links,.meta{gap:6px 19px;font-size:14px;color:var(--muted)}
.actions a:first-child{color:inherit}
.columns{display:grid;grid-template-columns:minmax(0,1fr) 27%;gap:7%;margin-top:32px}
h2,h3,nav span{text-wrap:balance}
h2{font-size:clamp(24px,2.4vw,32px);line-height:1.48;font-weight:720}
p{margin:14px 0;line-height:1.92;font-size:17px}
.lead{padding:0 0 27px;border-bottom:1px solid var(--line)}
.lead p{color:var(--muted);margin-bottom:0}
article{padding:30px 0;border-bottom:1px solid var(--line);scroll-margin-top:84px}
article:first-child{padding-top:0}
.meta b,.question strong,small{color:var(--ink)}
.meta span,.original{font-size:13px;color:var(--muted)}
h3{font-size:23px;font-weight:700;line-height:1.5;margin-top:9px}
.excerpt{font-size:15px;color:var(--muted);line-height:1.65}
.original{line-height:1.5;margin:5px 0 12px}
.question{padding-left:16px;border-left:3px solid var(--vp-c-brand-2);font-size:15px;line-height:1.85;margin:18px 0}
.links{gap:4px 22px}
aside{font-size:14px}
.sticky{position:sticky;top:94px}
select{display:block;width:100%;padding:9px 25px 9px 10px;border:1px solid var(--line);border-radius:5px;appearance:auto;cursor:pointer;background:var(--vp-c-bg);font-size:14px;text-overflow:ellipsis;margin-top:10px}
nav,details{border-top:1px solid var(--line);padding-top:19px;margin:22px 0}
nav a{display:flex;align-items:baseline;gap:13px;color:var(--muted);font-weight:450;margin-top:13px;line-height:1.65;transition:transform .18s,color .18s}
nav a:hover,nav a.active{transform:translateX(3px);color:var(--ink);text-decoration:none}
nav small{flex:none}
nav span{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
summary{cursor:pointer;font-weight:600}
details p{font-size:14px;color:var(--muted)}
@media(max-width:800px){
  .paper{padding:0 21px 45px}header{padding:23px 0 19px;position:relative}
  .export{align-items:stretch;flex-direction:column;font-size:13px;gap:9px;padding:15px 0}
  .arm{position:absolute;width:23%;right:0;top:27px;max-width:130px}
  .actions{font-size:12px;gap:6px 12px}.columns{display:flex;flex-direction:column;gap:22px;margin-top:22px}
  aside{order:-1}.sticky{display:flex;gap:10px;align-items:center;flex-wrap:wrap;position:static}
  nav,.row strong,.sticky>a{display:none}select{width:135px;margin:0;padding:5px;font-size:13px}
  details{border:0;margin:0 0 0 auto;padding:0}details[open]{width:100%}
  h3{font-size:20px}p{font-size:16px}article{padding:22px 0}.links{gap:12px}.meta{font-size:13px}
}
@media(max-width:365px){.arm,.row{display:none}}
@media(prefers-reduced-motion:reduce){nav a{transition:none;transform:none!important}}
</style>
