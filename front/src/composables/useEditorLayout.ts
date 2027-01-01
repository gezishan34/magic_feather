import { ref } from 'vue'

/** 上侧详细菜单栏（Ribbon）展开状态，供顶部栏与左右侧栏共享 */
const ribbonOpen = ref(true)

export function useEditorLayout() {
  function toggleRibbon() {
    ribbonOpen.value = !ribbonOpen.value
  }

  return { ribbonOpen, toggleRibbon }
}
