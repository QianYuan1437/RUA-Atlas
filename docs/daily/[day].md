---
layout: page
sidebar: false
title: 机器人前沿日报
---

<script setup>
import Daily from './Daily.vue'
import { useData } from 'vitepress'
const { params } = useData()
</script>

<Daily :edition="params.issue" />
