<template>
  <div class="ribbon-group quick-actions-group">
    <div class="group-body">
      <div class="quick-grid">
        <IconButton :icon="IconId.Cut" label="剪切" @click="dispatch(CommandId.Cut)" />
        <IconButton :icon="IconId.Copy" label="复制" @click="dispatch(CommandId.Copy)" />
        <IconButton :icon="IconId.Paste" label="粘贴" @click="dispatch(CommandId.Paste)" />
        <IconButton
          :icon="IconId.FormatPainter"
          label="格式刷"
          :active="painterActive"
          @click="toggleFormatPainter"
        />
      </div>
    </div>
    <span class="group-label">剪贴板</span>
  </div>
</template>

<script setup lang="ts">
import IconButton from '@/components/common/IconButton.vue'
import { IconId } from '@/icons/registry'
import { CommandId, stage } from '@/rainbow'
import { useFormatPainter } from '@/composables/useFormatPainter'

const { active: painterActive, toggle: toggleFormatPainter } = useFormatPainter()

function dispatch(command: CommandId) {
  try {
    stage?.commandController.bus.dispatch(command)
  } catch (err) {
    console.warn('执行菜单动作出错：', err)
  }
}
</script>

<style scoped>
.quick-grid {
  display: grid;
  grid-template-columns: repeat(2, 30px);
  gap: 4px;
}
</style>
