<template>
    <!-- 单行下拉选择框对话框：v-model 绑定对话框显隐状态 -->
    <el-dialog
        v-model="dialogVisible"
        :title="title"
        width="400px"
    >
        <el-select
            v-model="innerSelectValue"
            :placeholder="placeholder"
            class="w-full"
            @keyup.enter="handleSubmit"
        >
            <el-option
                v-for="item in options"
                :key="item.value"
                :label="item.label"
                :value="item.value"
            />
        </el-select>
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

// 定义选项项类型
interface SelectOption {
    label: string
    value: string | number
}

// 定义组件属性（两个 v-model 对应的属性：dialog显隐 + 下拉框选择值）
const props = defineProps({
    title: {
        type: String,
        default: '下拉选择对话框'
    },
    placeholder: {
        type: String,
        default: '请选择'
    },
    visible: {  //显隐状态
        type: Boolean,
        default: false
    },
    modelValue: {  //下拉框选择值
        type: [String, Number],
        default: ''
    },
    // 下拉选项列表
    options: {
        type: Array as () => SelectOption[],
        default: () => []
    },
    // 是否可清空选择
    clearable: {
        type: Boolean,
        default: false
    }
})

// 定义组件事件（两个 v-model 对应的更新事件 + 自定义提交事件）
const emit = defineEmits<{
    // 下拉框选中值
    (e: 'update:modelValue', value: string | number): void,
    // 自定义提交事件：向外部派发最终确认的值
    (e: 'submit', value: string | number): void
}>()

// 组件内部响应式数据
const dialogVisible = ref<boolean>(props.visible)
const innerSelectValue = ref<string | number>(props.modelValue)

// 监听选择值（外部 → 内部：外部修改 selectValue 时，同步更新内部选择值）
watch(
    () => props.modelValue,
    (newValue) => {
        innerSelectValue.value = newValue
    }
)

// 同步选择值（内部 → 外部：内部选择值变化时，同步更新外部 selectValue）
watch(
    innerSelectValue,
    (newValue) => {
        emit('update:modelValue', newValue)
    }
)

// 取消按钮处理方法
const handleCancel = () => {
    // 取消时：恢复选择值为外部初始传入的值（避免未提交的修改污染外部数据）
    innerSelectValue.value = props.modelValue
    dialogVisible.value = false
}

// 提交处理方法
const handleSubmit = () => {
    // 派发提交事件，传递最终确认的值
    emit('submit', innerSelectValue.value);
    // 提交后关闭对话框
    dialogVisible.value = false
}
</script>

<style scoped>
.w-full {
    width: 100%;
}
</style>