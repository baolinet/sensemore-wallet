<script setup lang="ts">
import { useRouter } from 'vue-router'
import { NIcon, NButton } from 'naive-ui'
import { ArrowBackOutline } from '@vicons/ionicons5'

const router = useRouter()
</script>

<template>
  <div class="flex flex-col h-screen bg-page">
    <div class="px-5 pt-6 pb-2 flex items-center gap-4 bg-white sticky top-0 z-40">
      <n-icon size="24" class="cursor-pointer" @click="router.back()">
        <ArrowBackOutline />
      </n-icon>
      <h1 class="text-xl font-bold text-t1">转账</h1>
    </div>
    <div class="flex-1 flex flex-col items-center justify-center p-5">
      <div class="text-6xl mb-4">💸</div>
      <h2 class="text-lg font-medium text-t1 mb-2">转账功能开发中</h2>
      <p class="text-t3 text-center">我们正在为您构建安全的转账体验。</p>
      <n-button type="primary" class="mt-8" @click="router.push('/')">
        返回首页
      </n-button>
    </div>
  </div>
</template>
