<template>
  <div class="editor-root" :class="{ 'ribbon-collapsed': !ribbonOpen }">
    <TopToolbar
      :class="{'no-event': !isEvent}"
      @click-save="stage?.save()"
      @click-export="exportDialogVisible = true"
    />
    <Sidebar :class="{'no-event': !isEvent}" />
    <LayerPanel :class="{'no-event': !isEvent}" />
    <ShortcutTable :class="{'no-event': !isEvent}" />
    <ContextMenu :class="{'no-event': !isEvent}" />
    <canvas id="canvas" ref="canvasRef"></canvas>

    <!--新建文档弹出框-->
    <InputDialog
      :visible="createDocDialog.visible"
      v-model="createDocDialog.name.value"
      title="新建文档"
      placeholder="请输入文档名称"
      @submit="confirmCreateDocument"
    />

    <!--导出文档弹出框-->
    <ExportDialog
      v-model:visible="exportDialogVisible"
      @load="handleLoad"
      @create="handleCreate"
    />
  </div>
</template>

<script setup lang="ts">
import type { IDocument } from "@/check/types";
import { stage, Stage, type IExportOption } from "@/rainbow";
import { onMounted, onUnmounted, provide, ref, watch } from "vue";
import { ElMessage } from "element-plus";
import { DocumentRequest } from "@/axios/request";
import LayerPanel from "@/components/LayerPanel.vue";
import TopToolbar from "@/components/toolbar/TopToolbar.vue";
import { HintUtil } from "@/utils/hintUtil";
import { useEditorLayout } from "@/composables/useEditorLayout";

const { ribbonOpen, uiInsets } = useEditorLayout();

// 将顶部工具栏/左右侧栏占位同步给画布，用于对齐标尺与参考线
function syncUiInsets() {
    if (!stage) return;
    stage.setUiInsets({ ...uiInsets.value });
}

watch(uiInsets, () => {
    syncUiInsets();
});

const isEvent = ref<boolean>(true);
const canvasRef = ref<HTMLCanvasElement>();
const document = ref<IDocument | null>(null);
const exportDialogVisible = ref<boolean>(false);  // 导出文档弹出框开关
const loadEditor = async ()=>{
    canvasRef.value?.addEventListener('mousedown', (e) => {
        if(e.buttons === 1) {
            isEvent.value = false;
        }
    });
    HintUtil.showLoading();
    try{
        let snapshootStr: string | undefined;
        if(documentId !== undefined){
            document.value = await loadDocument(documentId);
            snapshootStr = document.value.data;
        }
        Stage.init({
            el: "#canvas",
            snapshootStr
        });
        syncUiInsets();
        stage?.setSaveCallback(handleSave);
    }catch(err){
        ElMessage.error("加载文档失败");
        throw err;
    }finally{
        HintUtil.closeLoading();
    }
};
let loadExportDialog: () => void;
provide('drawData', ()=>document.value?.data || '');
onMounted(async ()=>{
    await loadEditor();
    loadExportDialog();
});
onUnmounted(()=>{
    stage?.destroy();
});

let documentId = window.history.state.id;
const createDocDialog = {  // 创建文档
  visible: ref<boolean>(false),  //开关
  name: ref<string>(''),  //文档名称
  data: ''
};

// 定义开关变量，控制是否弹出提示（默认开启，用户保存后关闭）
let needUnloadTip = false;

// 页面卸载前事件监听
window.addEventListener('beforeunload', function(e) {
  // 只有开关为 true 时，才触发提示
  if (!needUnloadTip) {
    return; // 不触发提示，直接放行
  }
  e.preventDefault();
  const tipText = '未保存的内容将会丢失，请谨慎操作！';
  return tipText;
});

window.addEventListener('mouseup', (e) => {
    isEvent.value = true;
});

// 保存回调
async function handleSave(data: string) {
    if(documentId === undefined) {
        createDocDialog.visible.value = true;
        createDocDialog.data = data;
        return;
    }else{
        try{
            const res = await DocumentRequest.saveDocumentData(documentId, data);
            if(res.code === 1) {
                ElMessage.success("文档保存成功");
            }else{
                throw new Error(res.context);
            }
        }catch(err){
            ElMessage.error("文档保存失败");
            throw err;
        }
    }
}

// 处理导出框创建
function handleCreate(callback: (blob: Blob|null)=>void) {
    loadExportDialog = () => {
        stage?.setExportCallback(callback);
    }
}

// 处理导出框加载
function handleLoad(option: IExportOption) {
    stage?.exportFile(option);
}

//新建文档
async function confirmCreateDocument() {
    try{
        const res = await DocumentRequest.addDocument({
            data: createDocDialog.data,
            name: createDocDialog.name.value
        });
        if(res.code === 1) {
            ElMessage.success("文档保存成功");
            documentId = res.data;
        }else{
            throw new Error(res.context);
        }
    }catch(err){
        ElMessage.error("文档保存失败");
        throw err;
    }
}

//加载文档
async function loadDocument(id: number): Promise<IDocument> {
    try{
        const res = await DocumentRequest.getDocumentById(id);
        if(res.code === 1) {
            return res.data;
        }else{
            throw new Error(res.context);
        }
    }catch(err){
        ElMessage.error("加载文档失败");
        throw err;
    }
}

</script>

<style scoped>
/* 单根节点满足 eslint vue/no-multiple-template-root；子元素多为 fixed，不参与文档流布局 */
.editor-root {
  display: contents;
}

.editor-root.ribbon-collapsed {
  --editor-top-offset: var(--editor-header-h);
}

#canvas {
    position: fixed;
    top: 0;
    left: 0;
    width: 100vw;
    height: 100vh;
    box-sizing: border-box; /* 排除边框/内边距影响 */
    z-index: 0; /* 画布处于底层，UI（侧边栏等）应有更高 z-index */
}

.no-event {
    pointer-events: none;
}

:deep(.no-event *) {
  pointer-events: none;  
}
</style>