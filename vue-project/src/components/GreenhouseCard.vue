<template>
  <div
    class="bg-white rounded-xl shadow-md p-4 flex flex-col gap-2 card-size"
    style="min-width: 320px; max-width: 400px; min-height: 320px"
  >
    <template v-if="isNew">
      <div
        v-if="!isEditing"
        class="flex flex-col justify-center items-center h-full"
        style="height: 220px; min-height: 220px"
      >
        <span class="text-7xl text-blue-600 mb-3" style="line-height: 1">+</span>
        <button
          class="py-2 px-6 bg-blue-600 text-white rounded hover:bg-blue-700 text-lg mt-2"
          @click="startEdit"
        >
          Добавить теплицу
        </button>
      </div>
      <div v-else class="w-full mt-2">
        <div class="flex flex-col gap-0">
          <input
            v-model="editData.name"
            placeholder="Название"
            class="border rounded px-2 py-1 mb-1"
          />
          <input
            v-model="editData.crop"
            placeholder="Культура"
            class="border rounded px-2 py-1 mb-1"
          />
          <select v-model="editData.brigadir" class="border rounded px-2 py-1 mb-1">
            <option value="">Выберите бригадира</option>
            <option v-for="b in brigadirs" :key="b.login" :value="b.login">{{ b.fio }}</option>
          </select>
          <input
            v-model="editData.wateringDays"
            placeholder="Частота поливов (через запятую)"
            class="border rounded px-2 py-1 mb-1"
          />
          <input
            v-model="editData.fertilizers"
            placeholder="Удобрения (через запятую)"
            class="border rounded px-2 py-1 mb-1"
          />
          <input
            v-model="editData.fertilizingDays"
            placeholder="Дни удобрения (через запятую)"
            class="border rounded px-2 py-1 mb-1"
          />
          <!-- Описание убрано -->
          <div class="flex gap-2 mt-2">
            <button
              class="py-1 px-4 bg-green-600 text-white rounded hover:bg-green-700"
              @click="saveNew"
            >
              Сохранить
            </button>
            <button
              class="py-1 px-4 bg-gray-400 text-white rounded hover:bg-gray-500"
              @click="cancelNew"
            >
              Отмена
            </button>
          </div>
        </div>
      </div>
    </template>
    <template v-else>
      <div v-if="!isEditing">
        <div class="font-bold text-lg">{{ greenhouse.name || '—' }}</div>
        <div class="text-gray-700">Культура: {{ greenhouse.crop || '—' }}</div>
        <div v-if="isAgronom" class="text-gray-700">Бригадир: {{ greenhouse.brigadir || '—' }}</div>
        <div class="text-gray-700">
          Частота поливов: <span>{{ wateringDaysText }}</span>
        </div>
        <div class="text-gray-700">
          Удобрения: <span>{{ fertilizersText }}</span>
        </div>
        <div class="text-gray-700">
          Дни удобрения: <span>{{ fertilizingDaysText }}</span>
        </div>
        <button
          v-if="isAgronom"
          class="mt-2 py-1 px-4 bg-blue-600 text-white rounded hover:bg-blue-700"
          @click="editExisting"
        >
          Редактировать
        </button>
      </div>
      <div v-else class="flex flex-col gap-0">
        <input
          v-model="editData.name"
          placeholder="Название"
          class="border rounded px-2 py-1 mb-1"
        />
        <input
          v-model="editData.crop"
          placeholder="Культура"
          class="border rounded px-2 py-1 mb-1"
        />
        <select v-model="editData.brigadir" class="border rounded px-2 py-1 mb-1">
          <option value="">Выберите бригадира</option>
          <option v-for="b in brigadirs" :key="b.login" :value="b.login">{{ b.fio }}</option>
        </select>
        <input
          v-model="editData.wateringDays"
          placeholder="Частота поливов (через запятую)"
          class="border rounded px-2 py-1 mb-1"
        />
        <input
          v-model="editData.fertilizers"
          placeholder="Удобрения (через запятую)"
          class="border rounded px-2 py-1 mb-1"
        />
        <input
          v-model="editData.fertilizingDays"
          placeholder="Дни удобрения (через запятую)"
          class="border rounded px-2 py-1 mb-1"
        />
        <!-- Описание убрано -->
        <div class="flex gap-2 mt-2">
          <button
            class="py-1 px-4 bg-green-600 text-white rounded hover:bg-green-700"
            @click="saveEdit"
          >
            Сохранить
          </button>
          <button
            class="py-1 px-4 bg-gray-400 text-white rounded hover:bg-gray-500"
            @click="cancelEdit"
          >
            Отмена
          </button>
        </div>
      </div>
    </template>
  </div>
</template>

<script setup lang="ts">
import { defineProps, ref, computed, defineEmits, onMounted } from 'vue'

const brigadirs = ref<{ login: string; fio: string }[]>([])
const emit = defineEmits(['save', 'cancel'])
async function fetchBrigadirs() {
  try {
    const res = await fetch('http://localhost:5000/api/users')
    const data = await res.json()
    brigadirs.value = data
      .filter((u: any) => u.role === 'brigadir')
      .map((u: any) => ({ login: u.login, fio: u.fio }))
  } catch (e) {
    brigadirs.value = []
  }
}
onMounted(() => {
  fetchBrigadirs()
})
interface Greenhouse {
  name: string
  crop: string
  brigadir: string
  wateringDays: string[]
  fertilizers: string[]
  fertilizingDays: string[]
  isSown: boolean
}
const props = defineProps<{
  greenhouse: Greenhouse
  role: string
}>()
const isAgronom = computed(() => props.role === 'agronom')
const isBrigadir = computed(() => props.role === 'brigadir')

const wateringDaysText = computed(() => props.greenhouse.wateringDays?.join(', ') || '—')
const fertilizersText = computed(() => props.greenhouse.fertilizers?.join(', ') || '—')
const fertilizingDaysText = computed(() => props.greenhouse.fertilizingDays?.join(', ') || '—')

const isEditing = ref(false)
const editData = ref({
  name: props.greenhouse.name || '',
  crop: props.greenhouse.crop || '',
  brigadir: props.greenhouse.brigadir || '',
  wateringDays: Array.isArray(props.greenhouse.wateringDays)
    ? props.greenhouse.wateringDays.join(', ')
    : '',
  fertilizers: Array.isArray(props.greenhouse.fertilizers)
    ? props.greenhouse.fertilizers.join(', ')
    : '',
  fertilizingDays: Array.isArray(props.greenhouse.fertilizingDays)
    ? props.greenhouse.fertilizingDays.join(', ')
    : '',
  // Описание убрано
})

function startEdit() {
  isEditing.value = true
}
function editExisting() {
  editData.value = {
    name: props.greenhouse.name || '',
    crop: props.greenhouse.crop || '',
    brigadir: props.greenhouse.brigadir || '',
    wateringDays: Array.isArray(props.greenhouse.wateringDays)
      ? props.greenhouse.wateringDays.join(', ')
      : '',
    fertilizers: Array.isArray(props.greenhouse.fertilizers)
      ? props.greenhouse.fertilizers.join(', ')
      : '',
    fertilizingDays: Array.isArray(props.greenhouse.fertilizingDays)
      ? props.greenhouse.fertilizingDays.join(', ')
      : '',
    // Описание убрано
  }
  isEditing.value = true
}
function saveEdit() {
  emit('save', {
    ...props.greenhouse,
    name: editData.value.name,
    crop: editData.value.crop,
    brigadir: editData.value.brigadir,
    wateringDays:
      typeof editData.value.wateringDays === 'string'
        ? editData.value.wateringDays.split(',').map((d: string) => d.trim())
        : [],
    fertilizers:
      typeof editData.value.fertilizers === 'string'
        ? editData.value.fertilizers.split(',').map((d: string) => d.trim())
        : [],
    fertilizingDays:
      typeof editData.value.fertilizingDays === 'string'
        ? editData.value.fertilizingDays.split(',').map((d: string) => d.trim())
        : [],
    isSown: !!editData.value.crop,
  })
  isEditing.value = false
}
function cancelEdit() {
  isEditing.value = false
}

function saveNew() {
  emit('save', {
    name: editData.value.name,
    crop: editData.value.crop,
    brigadir: editData.value.brigadir,
    wateringDays:
      typeof editData.value.wateringDays === 'string'
        ? editData.value.wateringDays.split(',').map((d: string) => d.trim())
        : [],
    fertilizers:
      typeof editData.value.fertilizers === 'string'
        ? editData.value.fertilizers.split(',').map((d: string) => d.trim())
        : [],
    fertilizingDays:
      typeof editData.value.fertilizingDays === 'string'
        ? editData.value.fertilizingDays.split(',').map((d: string) => d.trim())
        : [],
    isSown: !!editData.value.crop,
  })
  isEditing.value = false
}
function cancelNew() {
  emit('cancel')
  isEditing.value = false
}
</script>

<script lang="ts">
export default {}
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
