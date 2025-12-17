<script setup lang="ts">
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { NIcon, NAvatar } from 'naive-ui'
import { 
  PaperPlaneOutline, 
  DownloadOutline, 
  NotificationsOutline,
  QrCodeOutline,
  CloseCircleOutline,
  CardOutline,
  ReceiptOutline,
} from '@vicons/ionicons5'

const router = useRouter()
const showEmergency = ref(true)
const hideBalance = ref(false)

const navigateTo = (path: string) => {
  router.push(path)
}
</script>

<template>
  <div class="flex flex-col h-full bg-page relative overflow-hidden">
    
    <!-- 1. Emergency Bar -->
    <div v-if="showEmergency" class="bg-warning text-white px-4 py-2 text-sm flex justify-between items-center z-50">
      <span>⚠️ 系统维护通知：今晚 02:00 进行系统升级。</span>
      <n-icon size="20" class="cursor-pointer" @click="showEmergency = false">
        <CloseCircleOutline />
      </n-icon>
    </div>

    <!-- 2. Header -->
    <div class="px-5 pt-6 pb-2 flex justify-between items-center bg-white sticky top-0 z-40">
      <div class="flex items-center gap-3">
        <n-avatar round size="medium" src="https://ui-avatars.com/api/?name=User&background=0D8ABC&color=fff" />
        <div>
          <div class="text-xs text-t3">早上好,</div>
          <div class="text-t1 font-bold">Sensemore 用户</div>
        </div>
      </div>
      <div class="flex gap-4 text-t1">
        <div @click="navigateTo('/profile')" class="cursor-pointer">
          <n-icon size="24"><QrCodeOutline /></n-icon>
        </div>
        <div @click="navigateTo('/notifications')" class="cursor-pointer">
          <n-icon size="24"><NotificationsOutline /></n-icon>
        </div>
      </div>
    </div>

    <div class="flex-1 overflow-y-auto px-5 pb-20">
      
      <!-- 3. Asset Hero Card (Color Tile) -->
      <div class="mt-4 bg-primary text-white rounded-2xl p-6 shadow-lg relative overflow-hidden transform transition active:scale-95 duration-200">
         <!-- Geometric Decoration -->
         <div class="absolute -right-6 -top-6 w-32 h-32 bg-white opacity-10 rounded-full blur-2xl"></div>
         
         <div class="flex justify-between items-start mb-2">
           <span class="text-sm opacity-90">总资产 (CNY)</span>
           <div @click="hideBalance = !hideBalance" class="cursor-pointer text-xl">
             {{ hideBalance ? '🙈' : '👁️' }}
           </div>
         </div>
         
         <div class="text-4xl font-bold font-sans tracking-tight mb-6">
           {{ hideBalance ? '****' : '¥ 12,450.00' }}
         </div>
         
         <div class="flex gap-4">
            <div class="flex items-center gap-1 bg-white/20 px-3 py-1.5 rounded-lg text-sm backdrop-blur-sm">
               <span class="text-green-300">↑</span> +¥240.50 (今日)
            </div>
         </div>
      </div>

      <!-- 4. King Kong Grid (Shortcuts) -->
      <div class="grid grid-cols-4 gap-4 mt-6">
        <div @click="navigateTo('/transfer')" class="flex flex-col items-center gap-2 cursor-pointer active:opacity-70 transition">
           <div class="w-12 h-12 bg-primary/10 rounded-full flex items-center justify-center text-primary">
             <n-icon size="24"><PaperPlaneOutline /></n-icon>
           </div>
           <span class="text-xs text-t2 font-medium">转账</span>
        </div>
        <div @click="navigateTo('/receive')" class="flex flex-col items-center gap-2 cursor-pointer active:opacity-70 transition">
           <div class="w-12 h-12 bg-primary/10 rounded-full flex items-center justify-center text-primary">
             <n-icon size="24"><DownloadOutline /></n-icon>
           </div>
           <span class="text-xs text-t2 font-medium">收款</span>
        </div>
        <div @click="navigateTo('/cards')" class="flex flex-col items-center gap-2 cursor-pointer active:opacity-70 transition">
           <div class="w-12 h-12 bg-primary/10 rounded-full flex items-center justify-center text-primary">
             <n-icon size="24"><CardOutline /></n-icon>
           </div>
           <span class="text-xs text-t2 font-medium">卡券</span>
        </div>
        <div @click="navigateTo('/bills')" class="flex flex-col items-center gap-2 cursor-pointer active:opacity-70 transition">
           <div class="w-12 h-12 bg-primary/10 rounded-full flex items-center justify-center text-primary">
             <n-icon size="24"><ReceiptOutline /></n-icon>
           </div>
           <span class="text-xs text-t2 font-medium">账单</span>
        </div>
      </div>

      <!-- 5. Recent Activity -->
      <div class="mt-8">
        <div class="flex justify-between items-center mb-4">
          <h3 class="text-lg font-bold text-t1">最近动态</h3>
          <span class="text-sm text-primary cursor-pointer" @click="navigateTo('/bills')">查看全部</span>
        </div>
        
        <div class="space-y-4">
           <!-- Item 1 -->
           <div class="flex items-center justify-between p-4 bg-white rounded-xl shadow-sm border border-border1">
             <div class="flex items-center gap-3">
               <div class="w-10 h-10 rounded-full bg-orange-100 flex items-center justify-center text-orange-500">
                  ☕️
               </div>
               <div>
                 <div class="font-bold text-t1">星巴克咖啡 (Starbucks)</div>
                 <div class="text-xs text-t4">今天, 10:23 AM</div>
               </div>
             </div>
             <span class="font-bold text-t1">-¥34.50</span>
           </div>
           
           <!-- Item 2 -->
           <div class="flex items-center justify-between p-4 bg-white rounded-xl shadow-sm border border-border1">
             <div class="flex items-center gap-3">
               <div class="w-10 h-10 rounded-full bg-blue-100 flex items-center justify-center text-blue-500">
                  📥
               </div>
               <div>
                 <div class="font-bold text-t1">Alice 的转账</div>
                 <div class="text-xs text-t4">昨天, 14:00 PM</div>
               </div>
             </div>
             <span class="font-bold text-success">+¥500.00</span>
           </div>

           <!-- Item 3 -->
           <div class="flex items-center justify-between p-4 bg-white rounded-xl shadow-sm border border-border1">
             <div class="flex items-center gap-3">
               <div class="w-10 h-10 rounded-full bg-purple-100 flex items-center justify-center text-purple-500">
                  🛒
               </div>
               <div>
                 <div class="font-bold text-t1">Apple 服务订阅</div>
                 <div class="text-xs text-t4">自动扣款服务</div>
               </div>
             </div>
             <span class="font-bold text-t1">-¥68.00</span>
           </div>
        </div>
      </div>
      
    </div>
  </div>
</template>

<style scoped>
/* Hide scrollbar for clean UI */
::-webkit-scrollbar {
  width: 0px;
}
</style>
