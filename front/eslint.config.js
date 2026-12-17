/**
 * Vue 3 项目 ESLint（Flat Config）
 * - eslint-plugin-vue 的 `flat/recommended` 仅适用于 Vue 3，已含正确的 v-model / 多根模板等规则
 * @see https://eslint.vuejs.org/user-guide/#bundle-configurations
 */
import js from '@eslint/js'
import pluginVue from 'eslint-plugin-vue'
import globals from 'globals'
import tseslint from 'typescript-eslint'
import vueParser from 'vue-eslint-parser'

export default tseslint.config(
  {
    ignores: [
      'dist',
      'node_modules',
      // Rainbow 为独立 npm 包源码，由包内自有规则构建；应用层不重复 Lint
      'src/rainbow/**',
    ],
  },
  js.configs.recommended,
  ...tseslint.configs.recommended,
  ...pluginVue.configs['flat/recommended'],
  {
    files: ['**/*.{js,mjs,cjs,ts,mts,cts,vue}'],
    languageOptions: {
      ecmaVersion: 'latest',
      sourceType: 'module',
      globals: {
        ...globals.browser,
      },
    },
  },
  {
    files: ['**/*.vue'],
    languageOptions: {
      parser: vueParser,
      parserOptions: {
        parser: tseslint.parser,
        ecmaVersion: 'latest',
        sourceType: 'module',
        extraFileExtensions: ['.vue'],
      },
    },
  },
)
