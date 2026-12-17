// Vue路径别名类型声明
declare module '@/stores/userStore' {
  import { useUserStore } from '../stores/userStore'
  export { useUserStore }
}

declare module '@/stores/*' {
  const store: any
  export default store
}

declare module '@/components/*' {
  import { DefineComponent } from 'vue'
  const component: DefineComponent<{}, {}, any>
  export default component
}

declare module '@/route_view/*' {
  import { DefineComponent } from 'vue'
  const component: DefineComponent<{}, {}, any>
  export default component
}

declare module '@/axios/*' {
  const axios: any
  export default axios
}

declare module '@/utils/*' {
  const util: any
  export default util
}

// 全局路径别名声明
declare module '@/*' {
  const value: any
  export default value
}