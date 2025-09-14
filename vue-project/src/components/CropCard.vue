<template>
  <div class="bg-white rounded shadow p-4 flex flex-col gap-2 card-size">
    <div v-if="isNew && role === 'agronom'">
      <div v-if="!editMode" class="add-card-center">
        <span class="text-4xl text-blue-600">+</span>
        <button
          class="mt-2 py-1 px-4 bg-blue-600 text-white rounded hover:bg-blue-700"
          @click="editMode = true"
        >
          Добавить культуру
        </button>
      </div>
      <div v-else>
        <input
          v-model="localCrop.name"
          placeholder="Название"
          class="border rounded px-2 py-1 mb-1"
        />
        <input
          v-model="localCrop.latinName"
          placeholder="Латинское название"
          class="border rounded px-2 py-1 mb-1"
        />
        <input
          v-model="localCrop.greenhouses"
          placeholder="Теплицы (через запятую)"
          class="border rounded px-2 py-1 mb-1"
        />
        <input
          v-model="localCrop.fertilizers"
          placeholder="Удобрения (через запятую)"
          class="border rounded px-2 py-1 mb-1"
        />
        <input
          v-model="localCrop.wateringFrequency"
          placeholder="Частота полива"
          class="border rounded px-2 py-1 mb-1"
        />
        <input
          v-model="localCrop.fertilizingFrequency"
          placeholder="Частота удобрения"
          class="border rounded px-2 py-1 mb-1"
        />
        <textarea
          v-model="localCrop.description"
          placeholder="Описание"
          class="border rounded px-2 py-1 mb-1"
        />
        <div class="flex gap-2 mt-2">
          <button @click="saveAndReset" class="bg-green-500 text-white px-3 py-1 rounded">
            Сохранить
          </button>
          <button
            @click="($emit('cancel'), (editMode = false))"
            class="bg-gray-300 px-3 py-1 rounded"
          >
            Отмена
          </button>
        </div>
      </div>
    </div>
    <div v-else>
      <div class="font-bold text-lg">{{ crop.name }}</div>
      <div class="italic text-gray-500">{{ crop.latinName }}</div>
      <div><span class="font-semibold">Теплицы:</span> {{ crop.greenhouses.join(', ') }}</div>
      <div><span class="font-semibold">Удобрения:</span> {{ crop.fertilizers.join(', ') }}</div>
      <div><span class="font-semibold">Частота полива:</span> {{ crop.wateringFrequency }}</div>
      <div>
        <span class="font-semibold">Частота удобрения:</span> {{ crop.fertilizingFrequency }}
      </div>
      <div class="text-sm text-gray-700 mt-2">{{ crop.description }}</div>
      <div v-if="role === 'agronom'" class="flex gap-2 mt-2">
        <button @click="editMode = true" class="bg-blue-500 text-white px-3 py-1 rounded">
          Редактировать
        </button>
      </div>
      <div v-if="editMode && role === 'agronom'">
        <input
          v-model="localCrop.name"
          placeholder="Название"
          class="border rounded px-2 py-1 mb-1"
        />
        <input
          v-model="localCrop.latinName"
          placeholder="Латинское название"
          class="border rounded px-2 py-1 mb-1"
        />
        <input
          v-model="localCrop.greenhouses"
          placeholder="Теплицы (через запятую)"
          class="border rounded px-2 py-1 mb-1"
        />
        <input
          v-model="localCrop.fertilizers"
          placeholder="Удобрения (через запятую)"
          class="border rounded px-2 py-1 mb-1"
        />
        <input
          v-model="localCrop.wateringFrequency"
          placeholder="Частота полива"
          class="border rounded px-2 py-1 mb-1"
        />
        <input
          v-model="localCrop.fertilizingFrequency"
          placeholder="Частота удобрения"
          class="border rounded px-2 py-1 mb-1"
        />
        <textarea
          v-model="localCrop.description"
          placeholder="Описание"
          class="border rounded px-2 py-1 mb-1"
        />
        <div class="flex gap-2 mt-2">
          <button @click="saveEdit" class="bg-green-500 text-white px-3 py-1 rounded">
            Сохранить
          </button>
          <button @click="cancelEdit" class="bg-gray-300 px-3 py-1 rounded">Отмена</button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, watch, defineProps, defineEmits } from 'vue'
const props = defineProps({
  crop: { type: Object, required: true },
  role: { type: String, required: true },
  isNew: { type: Boolean, default: false },
})
const emit = defineEmits(['save', 'cancel'])
const editMode = ref(false)
const localCrop = ref({ ...props.crop })
watch(
  () => props.crop,
  (val) => {
    localCrop.value = { ...val }
  },
)
function save() {
  emit('save', localCrop.value)
}
function saveAndReset() {
  emit('save', localCrop.value)
  editMode.value = false
  localCrop.value = { ...props.crop }
}
function saveEdit() {
  editMode.value = false
  emit('save', localCrop.value)
}
function cancelEdit() {
  editMode.value = false
  localCrop.value = { ...props.crop }
}
</script>

<style scoped>
.card-size {
  min-width: 320px;
  max-width: 400px;
  min-height: 320px;
  box-sizing: border-box;
  position: relative;
}
.add-card-center {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
}
</style>
