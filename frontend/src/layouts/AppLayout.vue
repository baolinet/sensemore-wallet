<script setup lang="ts">
import { useRouter, useRoute } from 'vue-router'
import { NIcon } from 'naive-ui'
import { 
  ScanOutline, 
  WalletOutline,
  NotificationsOutline,
  QrCodeOutline,
} from '@vicons/ionicons5'

const router = useRouter()
const route = useRoute()

const isActive = (path: string) => route.path === path

const navigateTo = (path: string) => {
  router.push(path)
}
</script>

<template>
  <div class="h-screen flex flex-col bg-page">
    <div class="flex-1 overflow-hidden">
      <router-view v-slot="{ Component }">
        <transition name="fade" mode="out-in">
          <component :is="Component" />
        </transition>
      </router-view>
    </div>

    <!-- Bottom Nav (Simple Floating) -->
    <div class="fixed bottom-6 left-6 right-6 bg-white/90 backdrop-blur-md shadow-2xl rounded-full p-4 flex justify-around items-center z-50 border border-white/20">
       <n-icon 
         size="26" 
         class="cursor-pointer transition" 
         :class="isActive('/') ? 'text-primary' : 'text-t4 hover:text-primary'"
         @click="navigateTo('/')"
       >
         <WalletOutline />
       </n-icon>
       
       <n-icon 
         size="26" 
         class="cursor-pointer transition"
         :class="isActive('/scan') ? 'text-primary' : 'text-t4 hover:text-primary'"
         @click="navigateTo('/scan')"
       >
         <ScanOutline />
       </n-icon>
       
       <n-icon 
         size="26" 
         class="cursor-pointer transition"
         :class="isActive('/notifications') ? 'text-primary' : 'text-t4 hover:text-primary'"
         @click="navigateTo('/notifications')"
       >
         <NotificationsOutline />
       </n-icon>
       
       <n-icon 
         size="26" 
         class="cursor-pointer transition"
         :class="isActive('/profile') ? 'text-primary' : 'text-t4 hover:text-primary'"
         @click="navigateTo('/profile')"
       >
         <QrCodeOutline />
       </n-icon>
    </div>
  </div>
</template>

<style scoped>
.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.2s ease;
}

.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}
</style>
