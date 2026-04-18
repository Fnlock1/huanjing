import { fileURLToPath, URL } from 'node:url'

import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
import vueJsx from '@vitejs/plugin-vue-jsx'
import vueDevTools from 'vite-plugin-vue-devtools'

// https://vite.dev/config/
export default defineConfig({
  plugins: [
    vue(),
    vueJsx(),
    // 暂时禁用 devtools，避免 inspector 插件报错
    // vueDevTools(),
  ],
  resolve: {
    alias: {
      '@': fileURLToPath(new URL('./src', import.meta.url))
    },
  },
  server: {
    port: 8082,
    proxy: {
      '/api': {
        target: 'http://localhost:8000',
        changeOrigin: true
        // 不去掉/api，因为后端需要这个前缀
      }
    }
  }
})
