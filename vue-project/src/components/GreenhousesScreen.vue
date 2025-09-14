<template>
  <div class="p-8">
    <h2 class="text-2xl font-bold mb-4">Теплицы</h2>
    <div class="mb-4 flex flex-col md:flex-row gap-4">
      <input
        v-model="search"
        placeholder="Поиск по названию или культуре"
        class="border rounded px-2 py-1 w-full md:w-1/3"
      />
      <select v-model="filterCrop" class="border rounded px-2 py-1 w-full md:w-1/4">
        <option value="">Все культуры</option>
        <option v-for="crop in uniqueCrops" :key="crop" :value="crop">{{ crop }}</option>
      </select>
      <!-- Фильтр по бригадиру только для агронома -->
      <template v-if="role === 'agronom'">
        <select v-model="filterBrigadir" class="border rounded px-2 py-1 w-full md:w-1/4">
          <option value="">Все бригадиры</option>
          <option v-for="brigadir in uniqueBrigadirs" :key="brigadir" :value="brigadir">
            {{ brigadir }}
          </option>
        </select>
      </template>
    </div>
    <div class="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-5 gap-6">
      <template v-if="role === 'agronom'">
        <GreenhouseCard
          :greenhouse="newGreenhouse"
          :role="role"
          :currentBrigadir="currentBrigadir"
          :isNew="true"
          @save="addGreenhouse"
          @cancel="resetNewGreenhouse"
        />
      </template>
      <GreenhouseCard
        v-for="gh in filteredGreenhouses"
        :key="gh.name + gh.brigadir"
        :greenhouse="gh"
        :role="role"
        :currentBrigadir="currentBrigadir"
        @save="handleEdit"
      />
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import GreenhouseCard from './GreenhouseCard.vue'
const role = ref('')
const currentBrigadir = ref('')
const search = ref('')
const filterCrop = ref('')
const filterBrigadir = ref('')
const greenhouses = ref<any[]>([])

onMounted(() => {
  role.value = localStorage.getItem('role') || ''
  currentBrigadir.value = localStorage.getItem('username') || ''
  fetchGreenhouses()
})

async function fetchGreenhouses() {
  try {
    const res = await fetch('http://localhost:5000/api/greenhouses')
    const data = await res.json()
    greenhouses.value = data.map((g: any) => ({
      greenhouse_id: g.greenhouse_id,
      name: g.name,
      crop: g.crop_name || '',
      crop_id: g.crop_id,
      brigadir: g.brigadir || '',
      wateringDays: g.wateringFrequency
        ? g.wateringFrequency.split(',').map((d: string) => d.trim())
        : [],
      fertilizers: g.fertilizers ? g.fertilizers.split(',').map((d: string) => d.trim()) : [],
      fertilizingDays: g.fertilizingFrequency
        ? g.fertilizingFrequency.split(',').map((d: string) => d.trim())
        : [],
      description: g.description || '',
      isSown: !!g.crop_id,
    }))
  } catch (e) {
    greenhouses.value = []
  }
}

const uniqueCrops = computed(() => {
  const crops = greenhouses.value.map((g) => g.crop).filter((c) => c)
  return Array.from(new Set(crops))
})
const uniqueBrigadirs = computed(() => {
  const brs = greenhouses.value.map((g) => g.brigadir)
  return Array.from(new Set(brs))
})

const filteredGreenhouses = computed(() => {
  let arr = greenhouses.value
  if (role.value === 'brigadir') {
    arr = arr.filter((g) => g.brigadir === currentBrigadir.value)
  }
  if (role.value === 'agronom') {
    arr = [...arr.filter((g) => !g.isSown), ...arr.filter((g) => g.isSown)]
  }
  if (search.value) {
    const s = search.value.toLowerCase()
    arr = arr.filter((g) => g.name.toLowerCase().includes(s) || g.crop.toLowerCase().includes(s))
  }
  if (filterCrop.value) {
    arr = arr.filter((g) => g.crop === filterCrop.value)
  }
  if (role.value === 'agronom' && filterBrigadir.value) {
    arr = arr.filter((g) => g.brigadir === filterBrigadir.value)
  }
  return arr
})
const newGreenhouse = ref({
  name: '',
  crop: '',
  crop_id: null,
  brigadir: '',
  wateringDays: [],
  fertilizers: [],
  fertilizingDays: [],
  description: '',
  isSown: false,
})

async function addGreenhouse(gh: any) {
  try {
    const res = await fetch('http://localhost:5000/api/greenhouses', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        crop_name: gh.crop,
        name: gh.name,
        description: gh.description,
        fertilizers: Array.isArray(gh.fertilizers) ? gh.fertilizers.join(',') : gh.fertilizers,
        wateringFrequency: Array.isArray(gh.wateringDays)
          ? gh.wateringDays.join(',')
          : gh.wateringDays,
        fertilizingFrequency: Array.isArray(gh.fertilizingDays)
          ? gh.fertilizingDays.join(',')
          : gh.fertilizingDays,
        brigadir: gh.brigadir,
        role: role.value,
      }),
    })
    const data = await res.json()
    if (data.success) {
      fetchGreenhouses()
      resetNewGreenhouse()
    }
  } catch (e) {}
}

async function editGreenhouse(gh: any) {
  try {
    const res = await fetch(`http://localhost:5000/api/greenhouses/${gh.greenhouse_id}`, {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        crop_name: gh.crop,
        name: gh.name,
        description: gh.description,
        fertilizers: Array.isArray(gh.fertilizers) ? gh.fertilizers.join(',') : gh.fertilizers,
        wateringFrequency: Array.isArray(gh.wateringDays)
          ? gh.wateringDays.join(',')
          : gh.wateringDays,
        fertilizingFrequency: Array.isArray(gh.fertilizingDays)
          ? gh.fertilizingDays.join(',')
          : gh.fertilizingDays,
        brigadir: gh.brigadir,
        role: role.value,
      }),
    })
    const data = await res.json()
    if (data.success) {
      fetchGreenhouses()
    }
  } catch (e) {}
}

function resetNewGreenhouse() {
  newGreenhouse.value = {
    name: '',
    crop: '',
    crop_id: null,
    brigadir: '',
    wateringDays: [],
    fertilizers: [],
    fertilizingDays: [],
    description: '',
    isSown: false,
  }
}

function handleEdit(gh: any) {
  editGreenhouse(gh)
}
</script>
