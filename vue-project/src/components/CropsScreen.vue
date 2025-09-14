<template>
  <div class="p-8">
    <h2 class="text-2xl font-bold mb-4">Культуры</h2>
    <div class="mb-4 flex flex-col md:flex-row gap-4">
      <input
        v-model="search"
        placeholder="Поиск по названию или латинскому"
        class="border rounded px-2 py-1 w-full md:w-1/3"
      />
      <select v-model="filterGreenhouse" class="border rounded px-2 py-1 w-full md:w-1/4">
        <option value="">Все теплицы</option>
        <option v-for="gh in uniqueGreenhouses" :key="gh" :value="gh">{{ gh }}</option>
      </select>
    </div>
    <div
      class="grid"
      style="
        display: grid;
        grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
        gap: 10px;
        justify-items: start;
      "
    >
      <template v-if="role === 'agronom'">
        <CropCard
          :crop="newCrop"
          :role="role"
          :is-new="true"
          @save="addCrop"
          @cancel="resetNewCrop"
        />
      </template>
      <CropCard
        v-for="(cr, idx) in filteredCrops"
        :key="cr.name + cr.description + idx"
        :crop="cr"
        :role="role"
        @save="editCrop(idx, $event)"
      />
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import CropCard from './CropCard.vue'
const role = ref('')
onMounted(() => {
  role.value = localStorage.getItem('role') || ''
  fetchCrops()
})
const search = ref('')
const filterGreenhouse = ref('')
const crops = ref<any[]>([])

async function fetchCrops() {
  try {
    const res = await fetch('http://localhost:5000/api/crops')
    const data = await res.json()
    crops.value = data.map((c: any) => ({
      name: c.name,
      latinName: c.latinName,
      description: c.description,
      fertilizers: c.fertilizers ? c.fertilizers.split(',').map((d: string) => d.trim()) : [],
      greenhouses: c.greenhouses || [],
      wateringFrequency: c.wateringFrequency || '',
      fertilizingFrequency: c.fertilizingFrequency || '',
    }))
  } catch (e) {
    crops.value = []
  }
}

const uniqueGreenhouses = computed(() => {
  const all = crops.value.reduce((acc: string[], c) => acc.concat(c.greenhouses), [])
  return Array.from(new Set(all))
})
const filteredCrops = computed(() => {
  let arr = crops.value
  if (search.value) {
    const s = search.value.toLowerCase()
    arr = arr.filter(
      (c) => c.name.toLowerCase().includes(s) || (c.latinName || '').toLowerCase().includes(s),
    )
  }
  if (filterGreenhouse.value) {
    arr = arr.filter((c) => c.greenhouses.includes(filterGreenhouse.value))
  }
  return arr
})
const newCrop = ref({
  name: '',
  latinName: '',
  greenhouses: [],
  fertilizers: [],
  wateringFrequency: '',
  fertilizingFrequency: '',
  description: '',
})
async function addCrop(cr: any) {
  try {
    // Корректно разбиваем greenhouses по запятой
    let greenhousesArr = Array.isArray(cr.greenhouses)
      ? cr.greenhouses
      : typeof cr.greenhouses === 'string'
        ? cr.greenhouses.split(',').map((d: string) => d.trim())
        : []
    const res = await fetch('http://localhost:5000/api/crops', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        name: cr.name,
        latinName: cr.latinName,
        description: cr.description,
        fertilizers: Array.isArray(cr.fertilizers) ? cr.fertilizers.join(',') : cr.fertilizers,
        wateringFrequency: cr.wateringFrequency,
        fertilizingFrequency: cr.fertilizingFrequency,
        greenhouses: greenhousesArr,
        role: role.value,
      }),
    })
    const data = await res.json()
    if (data.success) {
      fetchCrops()
      resetNewCrop()
    }
  } catch (e) {}
}
function resetNewCrop() {
  newCrop.value = {
    name: '',
    latinName: '',
    greenhouses: [],
    fertilizers: [],
    wateringFrequency: '',
    fertilizingFrequency: '',
    description: '',
  }
}
async function editCrop(idx: number, cr: any) {
  try {
    let greenhousesArr = Array.isArray(cr.greenhouses)
      ? cr.greenhouses
      : (typeof cr.greenhouses === 'string' ? cr.greenhouses.split(',').map((d: string) => d.trim()) : [])
    const res = await fetch(`http://localhost:5000/api/crops/${cr.crop_id}`, {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        name: cr.name,
        latinName: cr.latinName,
        description: cr.description,
        fertilizers: Array.isArray(cr.fertilizers) ? cr.fertilizers.join(',') : cr.fertilizers,
        wateringFrequency: cr.wateringFrequency,
        fertilizingFrequency: cr.fertilizingFrequency,
        greenhouses: greenhousesArr,
        role: role.value,
      }),
    })
    const data = await res.json()
    if (data.success) {
      fetchCrops()
    }
  } catch (e) {}
}
</script>

<script lang="ts">
export default {}
</script>
