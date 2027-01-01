<template>
  <div class="ribbon-group tools-group">
    <div class="group-body">
      <div class="tools-grid">
        <IconButton
          v-for="item in tools"
          :key="item.value"
          :icon="item.iconId"
          :label="item.label"
          :active="selected === item.value"
          @click="select(item.value)"
        />
      </div>
    </div>
    <span class="group-label">工具</span>
  </div>
</template>

<script setup lang="ts">
import IconButton from '@/components/common/IconButton.vue'
import { IconId, type SpriteIconId } from '@/icons/registry'
import { MouseDrawType } from '@/rainbow'
import { useDrawTool } from '@/composables/useDrawTool'

const { selected, select } = useDrawTool()

const tools: { label: string; value: number; iconId: SpriteIconId }[] = [
  { label: '选择', value: MouseDrawType.Select, iconId: IconId.Select },
  { label: '拖拽', value: MouseDrawType.Drag, iconId: IconId.Drag },
  { label: '文本', value: MouseDrawType.Text, iconId: IconId.Text },
  { label: '自由画笔', value: MouseDrawType.FreePath, iconId: IconId.Pen },
]
</script>

<style scoped>
.tools-grid {
  display: grid;
  grid-template-columns: repeat(2, 30px);
  gap: 4px;
}
</style>
