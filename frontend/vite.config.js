import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

// https://vite.dev/config/
export default defineConfig({
  plugins: [vue()],
  server: {
    '/category': {
      target: 'http://localhost:8000',
      changeOrigin: true,
    },
    '/product': {
      target: 'http://localhost:8000',
      changeOrigin: true,
    },
  }
})
