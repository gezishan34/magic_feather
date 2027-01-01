import { reactive } from 'vue'
import type { IAuxiliaryConfig } from '@/rainbow'
import { stage } from '@/rainbow'

/** 辅助界面显示配置，与 Stage 内配置保持同步 */
const auxiliaryConfig = reactive<IAuxiliaryConfig>({
  showRulers: true,
  showGrid: true,
  showPageLines: true,
  showGuides: true,
})

export function useEditorAuxiliary() {
  function syncFromStage() {
    const config = stage?.auxiliaryConfig
    if (config) {
      Object.assign(auxiliaryConfig, config)
    }
  }

  function toggleAuxiliary(key: keyof IAuxiliaryConfig) {
    const next = !auxiliaryConfig[key]
    auxiliaryConfig[key] = next
    const patch: Partial<IAuxiliaryConfig> = {}
    patch[key] = next
    stage?.setAuxiliaryConfig(patch)
  }

  return { auxiliaryConfig, toggleAuxiliary, syncFromStage }
}
