import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
import AutoImport from 'unplugin-auto-import/vite'
import Components from 'unplugin-vue-components/vite'
import { ElementPlusResolver } from 'unplugin-vue-components/resolvers'
import path from 'path'

export default defineConfig({
  plugins: [
    vue(),
    AutoImport({
      resolvers: [ElementPlusResolver()],
    }),
    Components({
      // 1. 保留 Element Plus 组件的自动解析
      resolvers: [ElementPlusResolver()],
      // 2. 添加 dirs 配置，指定需要自动扫描的自定义组件目录
      dirs: [
        'src/components', // 默认扫描目录（保留，确保其他组件仍能自动导入）
        'src/general'     // 新增：你的 InputDialog.vue 所在的新目录
      ],
      // 可选补充：指定扫描的文件后缀（默认就是 vue，可省略）
      extensions: ['vue'],
      // 可选补充：是否深度扫描目录下的子目录（默认 true，可省略）
      deep: true
    })
  ],
  optimizeDeps: {
    exclude: ['rainbow']
  },
  resolve: {
    alias: {
      '@': path.resolve(__dirname, 'src'),
      'rainbow': path.resolve(__dirname, '@/rainbow/dist')
    }
  },
})