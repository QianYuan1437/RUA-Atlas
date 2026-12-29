<script setup>
import { withBase } from 'vitepress'
defineProps({ file: String, filename: String, label: String })
</script>

<template>
  <a class="download" :href="withBase(file)" :download="filename" target="_blank" rel="noopener">
    <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
      <path d="M12 3V15m-5-5 5 5 5-5M4 16v4h16v-4"/>
    </svg>
    {{ label }}
  </a>
</template>

<style scoped>
a.download{display:inline-flex;align-items:center;justify-content:center;gap:9px;padding:10px 17px;min-height:44px;white-space:nowrap;font-size:14px;font-weight:600;color:var(--vp-button-brand-text);background:var(--vp-button-brand-bg);border-radius:7px;transition:background .18s}
a.download:hover{background:var(--vp-button-brand-hover-bg);text-decoration:none}
a.weekly{margin-bottom:22px}
@media(max-width:800px){a.weekly{width:100%}}
</style>
