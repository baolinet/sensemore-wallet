<script setup lang="ts">
import { NConfigProvider, NGlobalStyle, NMessageProvider, NDialogProvider } from 'naive-ui'
import { RouterView } from 'vue-router'

// Custom Theme Overrides for Naive UI to match our Tailwind colors
const themeOverrides = {
  common: {
    primaryColor: '#0984F9',
    primaryColorHover: '#3072F6',
    successColor: '#00AE66',
    errorColor: '#FA3F3F',
    warningColor: '#FAAD14',
  }
}
</script>

<template>
  <n-config-provider :theme-overrides="themeOverrides">
    <n-global-style />
    <n-message-provider>
      <n-dialog-provider>
        <RouterView />
      </n-dialog-provider>
    </n-message-provider>
  </n-config-provider>
</template>
