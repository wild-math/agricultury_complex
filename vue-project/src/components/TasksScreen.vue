<template>
  <div class="p-8">
    <h2 class="text-2xl font-bold mb-4">Задачи</h2>
    <div
      class="grid"
      style="
        display: grid;
        grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
        gap: 10px;
        margin-bottom: 32px;
        justify-items: start;
      "
    >
      <TaskCard
        v-for="(task, idx) in sortedTasks"
        :key="task.id"
        :greenhouse="task.greenhouseName"
  :crop="getCrop(task.greenhouseName)"
        :task="task.type === 'watering' ? 'Полив' : 'Удобрение'"
        :done="task.completed"
        :deadline="task.dueDate"
        :role="role"
        :isOverdue="task.overdue"
        @done="markTaskDone(idx)"
      />
    </div>
    <!-- Удалено отображение теплиц для бригадира -->
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, computed } from 'vue'
import { getCurrentUTCDate, getCurrentWeekday } from '../utils/dateUtils'
import type { Task } from '../models/Task'
function getCrop(greenhouseName: string): string {
  const gh = greenhouses.value.find((g) => g.name === greenhouseName)
  return gh ? gh.crop : ''
}

const greenhouses = ref<any[]>([])

async function fetchGreenhouses() {
  try {
    const res = await fetch('http://localhost:5000/api/greenhouses')
    const data = await res.json()
    greenhouses.value = data.map((g: any) => ({
      name: g.name,
      crop: g.crop_name || '',
      brigadir: g.brigadir || '',
      wateringDays: g.wateringFrequency
        ? g.wateringFrequency.split(',').map((d: string) => d.trim())
        : [],
      fertilizers: g.fertilizers ? g.fertilizers.split(',').map((d: string) => d.trim()) : [],
      fertilizingDays: g.fertilizingFrequency
        ? g.fertilizingFrequency.split(',').map((d: string) => d.trim())
        : [],
      isSown: !!g.crop_name,
    }))
  } catch (e) {
    greenhouses.value = []
  }
}

const role = ref('')
const currentBrigadir = ref('')
onMounted(() => {
  role.value = localStorage.getItem('role') || ''
  currentBrigadir.value = localStorage.getItem('username') || ''
  fetchGreenhouses().then(() => {
    generateTodayTasks()
  })
})

const tasks = ref<Task[]>([])

function generateTodayTasks() {
  const today = getCurrentUTCDate()
  const weekday = getCurrentWeekday()
  let idCounter = 1
  const newTasks: Task[] = []
  // Keep previous tasks for overdue/retention logic
  const prevTasks = tasks.value.filter((t) => {
    // Keep incomplete tasks
    if (!t.completed) return true
    // Keep completed tasks for today, remove only if older than today
    return t.dueDate === today
  })
  greenhouses.value.forEach((gh) => {
    // Watering task for today
    if (gh.wateringDays.includes(weekday)) {
      newTasks.push({
        id: `${today}-watering-${gh.name}`,
        greenhouseName: gh.name,
        type: 'watering',
        dueDate: today,
        weekday,
        completed: false,
        overdue: false,
        brigadir: gh.brigadir,
      })
    }
    // Fertilizing task for today
    if (gh.fertilizingDays.includes(weekday)) {
      newTasks.push({
        id: `${today}-fertilizing-${gh.name}`,
        greenhouseName: gh.name,
        type: 'fertilizing',
        dueDate: today,
        weekday,
        completed: false,
        overdue: false,
        brigadir: gh.brigadir,
      })
    }
  })
  // Add overdue and completed tasks from previous days
  prevTasks.forEach((t) => {
    if (t.dueDate < today && !t.completed) {
      newTasks.push({ ...t, overdue: true })
    } else if (t.completed && t.dueDate === today) {
      newTasks.push({ ...t })
    }
  })
  tasks.value = newTasks
}

const sortedTasks = computed(() => {
  // Overdue first, then by greenhouse name
  return [...tasks.value].sort((a, b) => {
    if (a.overdue && !b.overdue) return -1
    if (!a.overdue && b.overdue) return 1
    return a.greenhouseName.localeCompare(b.greenhouseName)
  })
})

function markTaskDone(idx: number) {
  tasks.value[idx].completed = true
}

function markTaskUndone(idx: number) {
  tasks.value[idx].completed = false
}
</script>

<script lang="ts">
export default {}
</script>
