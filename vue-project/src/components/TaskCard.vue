<template>
  <div
    :class="[
      'bg-white rounded-xl shadow-md p-4 flex flex-col justify-between gap-2 card-size',
      { 'opacity-50': done },
    ]"
    style="height: 100%; min-width:320px; max-width:400px; min-height:320px;"
  >
    <div class="font-bold text-lg">{{ greenhouse }}</div>
    <div class="text-gray-700">Культура: {{ crop }}</div>
    <div class="text-gray-700">Задача: {{ task }}</div>
    <div class="text-xs text-gray-500">
      Срок: {{ deadline ? new Date(deadline).toLocaleDateString() : '—' }}
    </div>
    <div v-if="isOverdue" class="text-xs text-red-600 font-bold">Просрочено!</div>

    <!-- Dynamic content based on task type -->
    <template v-if="taskType === 'watering'">
      <label class="text-gray-600 text-sm">Объём воды (л):</label>
      <template v-if="props.role === 'brigadir'">
        <input
          v-model="waterVolume"
          type="number"
          min="0"
          class="border rounded px-2 py-1"
          :disabled="done"
        />
      </template>
      <template v-else>
        <span class="text-gray-800 font-semibold">{{ waterVolume || '—' }}</span>
      </template>
    </template>
    <template v-else-if="taskType === 'fertilizer'">
      <label class="text-gray-600 text-sm">Тип удобрения:</label>
      <template v-if="props.role === 'brigadir'">
        <select v-model="fertilizerType" class="border rounded px-2 py-1" :disabled="done">
          <option value="">Выберите</option>
          <option value="Азотное">Азотное</option>
          <option value="Фосфорное">Фосфорное</option>
          <option value="Калийное">Калийное</option>
        </select>
        <label class="text-gray-600 text-sm mt-1">Количество (кг):</label>
        <input
          v-model="fertilizerAmount"
          type="number"
          min="0"
          class="border rounded px-2 py-1"
          :disabled="done"
        />
      </template>
      <template v-else>
        <span class="text-gray-800 font-semibold">{{ fertilizerType || '—' }}</span>
        <br />
        <label class="text-gray-600 text-sm mt-1">Количество (кг):</label>
        <span class="text-gray-800 font-semibold">{{ fertilizerAmount || '—' }}</span>
      </template>
    </template>
    <template v-else-if="taskType === 'harvest'">
      <label class="text-gray-600 text-sm">Вес урожая (кг):</label>
      <template v-if="props.role === 'brigadir'">
        <input
          v-model="harvestWeight"
          type="number"
          min="0"
          class="border rounded px-2 py-1"
          :disabled="done"
        />
      </template>
      <template v-else>
        <span class="text-gray-800 font-semibold">{{ harvestWeight || '—' }}</span>
      </template>
    </template>

    <div class="flex flex-col mt-auto gap-2">
      <template v-if="props.role === 'brigadir'">
        <button
          v-if="!done"
          class="py-1 px-4 bg-blue-600 text-white rounded hover:bg-blue-700 transition-colors duration-200"
          @click="markDone"
        >
          Отметить выполнение
        </button>
        <button
          v-if="done"
          class="py-1 px-4 bg-gray-400 text-white rounded hover:bg-gray-500 transition-colors duration-200"
          @click="undoDone"
        >
          Отменить выполнение
        </button>
      </template>
      <span v-if="done" class="text-green-600 font-bold">Выполнено</span>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, defineProps, defineEmits, computed } from 'vue'
const props = defineProps<{
  greenhouse: string
  crop: string
  task: string
  done?: boolean
  deadline?: Date
  role?: string
}>()
const deadline = props.deadline
const isOverdue = computed(() => {
  return deadline && !done.value && new Date(deadline).getTime() < Date.now()
})
const emit = defineEmits(['done', 'undone'])
const done = ref(props.done ?? false)

// Dynamic fields
const waterVolume = ref(0)
const fertilizerType = ref('')
const fertilizerAmount = ref(0)
const harvestWeight = ref(0)

const taskType = computed(() => {
  if (props.task.toLowerCase().includes('полив')) return 'watering'
  if (props.task.toLowerCase().includes('удобр')) return 'fertilizer'
  if (props.task.toLowerCase().includes('сбор')) return 'harvest'
  return 'simple'
})

function markDone() {
  if (props.role !== 'brigadir') return
  done.value = true
  emit('done')
}
function undoDone() {
  if (props.role !== 'brigadir') return
  done.value = false
  emit('undone')
}
</script>

<script lang="ts">
export default {};
</script>

<style scoped>
.card-size {
  min-width: 260px;
  max-width: 260px;
  min-height: 220px;
  max-height: 340px;
  box-sizing: border-box;
}
</style>
