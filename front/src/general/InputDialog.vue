<template>
    <!-- 单行输入对话框：v-model 绑定对话框显隐状态 -->
    <el-dialog
        v-model="dialogVisible"
        :title="title"
        width="400px"
    >
        <el-input 
            v-model="innerInputValue"
            :placeholder="placeholder"
            @keyup.enter="handleSubmit"
        />
        <template #footer>
        <span class="dialog-footer">
            <el-button @click="handleCancel">取消</el-button>
            <el-button type="primary" @click="handleSubmit">确定</el-button>
        </span>
        </template>
    </el-dialog>
</template>

<script setup lang="ts">
import { ref, watch } from 'vue'

//  定义组件属性（两个 v-model 对应的属性：dialog显隐 + 输入框内容）
const props = defineProps({
    title: {
        type: String,
        default: '单行输入对话框'
    },
    placeholder: {
        type: String,
        default: '请输入'
    },
    // 第一个 v-model：对话框显隐状态（默认 modelValue）
    visible: {
        type: Boolean,
        default: false
    },
    // 第二个 v-model：输入框内容（自定义命名为 inputValue，对应 update:inputValue 事件）
    modelValue: {
        type: String,
        default: ''
    }
})

// 定义组件事件（两个 v-model 对应的更新事件 + 自定义提交事件）
const emit = defineEmits<{
    // 对话框显隐状态同步
    (e: 'update:modelValue', value: string): void,
    // 自定义提交事件：向外部派发最终确认的值
    (e: 'submit'): void
}>()

// 组件内部响应式数据
const dialogVisible = ref<boolean>(props.visible);
const innerInputValue = ref<string>(props.modelValue);

// 监听输入框内容（外部 → 内部：外部修改 modelValue 时，同步更新内部输入框）
watch(
    () => props.modelValue,
    (newValue) => {
        innerInputValue.value = newValue
    }
)

// 同步输入框内容（内部 → 外部：内部输入框内容变化时，同步更新外部 inputValue）
watch(
    innerInputValue,
    (newValue) => {
        emit('update:modelValue', newValue)
    }
)

// 取消按钮处理方法
const handleCancel = () => {
    // 取消时：恢复输入框为外部初始传入的值（避免未提交的修改污染外部数据）
    innerInputValue.value = props.modelValue
    dialogVisible.value = false
}

// 提交处理方法
const handleSubmit = () => {
    // 派发提交事件，传递最终确认的值
    emit('submit');
    // 提交后关闭对话框
    dialogVisible.value = false
}
</script>