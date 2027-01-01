<template>
  <div class="ribbon-group arrange-group">
    <div class="group-body">
      <div class="arrange-row">
        <IconButton
          v-for="item in alignActions"
          :key="item.label"
          :icon="item.iconId"
          :label="item.label"
          @click="dispatch(item.command)"
        />
      </div>
      <div class="arrange-row">
        <IconButton
          v-for="item in arrangeActions"
          :key="item.label"
          :icon="item.iconId"
          :label="item.label"
          @click="dispatch(item.command)"
        />
      </div>
    </div>
    <span class="group-label">排列</span>
  </div>
</template>

<script setup lang="ts">
import IconButton from '@/components/common/IconButton.vue'
import { IconId, type SpriteIconId } from '@/icons/registry'
import { CommandId, stage } from '@/rainbow'

interface ArrangeAction {
  label: string
  iconId: SpriteIconId
  command: CommandId
}

const alignActions: ArrangeAction[] = [
  { label: '左对齐', iconId: IconId.AlignLeft, command: CommandId.AlignLeft },
  { label: '水平居中', iconId: IconId.AlignHCenter, command: CommandId.AlignHCenter },
  { label: '右对齐', iconId: IconId.AlignRight, command: CommandId.AlignRight },
  { label: '顶部对齐', iconId: IconId.AlignTop, command: CommandId.AlignTop },
  { label: '垂直居中', iconId: IconId.AlignVCenter, command: CommandId.AlignVCenter },
  { label: '底部对齐', iconId: IconId.AlignBottom, command: CommandId.AlignBottom },
]

const arrangeActions: ArrangeAction[] = [
  { label: '置于顶层', iconId: IconId.LayerFront, command: CommandId.BringToFront },
  { label: '上移一层', iconId: IconId.LayerUp, command: CommandId.BringForward },
  { label: '下移一层', iconId: IconId.LayerDown, command: CommandId.SendBackward },
  { label: '置于底层', iconId: IconId.LayerBack, command: CommandId.SendToBack },
  { label: '水平等距分布', iconId: IconId.DistributeH, command: CommandId.DistributeH },
  { label: '垂直等距分布', iconId: IconId.DistributeV, command: CommandId.DistributeV },
]

function dispatch(command: CommandId) {
  try {
    stage?.commandController.bus.dispatch(command)
  } catch (err) {
    console.warn('执行排列动作出错：', err)
  }
}
</script>

<style scoped>
.arrange-row {
  display: grid;
  grid-template-columns: repeat(6, 30px);
  gap: 4px;
}
</style>
