import { ref } from 'vue'
import { MouseContext, MouseDrawType } from '@/rainbow'

const selected = ref<number>(MouseDrawType.Select)
const mouseContext = MouseContext.create()

/** 当前绘制工具状态，左侧图形栏与上侧“工具”分组共用 */
export function useDrawTool() {
  function select(value: number) {
    selected.value = value
    mouseContext.setState(value)
  }

  return { selected, select }
}
