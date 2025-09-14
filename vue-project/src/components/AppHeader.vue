<template>
  <header
    class="w-full h-[80px] bg-gradient-to-r from-gray-900 to-gray-700 flex items-center justify-between px-6 shadow-md"
  >
    <div class="flex items-center h-full w-[60%] divide-x divide-gray-600">
      <button
        class="flex-1 h-full text-lg font-semibold text-white bg-transparent hover:bg-gray-800 transition-colors duration-200"
        @click="emitNavigate('tasks')"
      >
        Задачи
      </button>
      <button
        class="flex-1 h-full text-lg font-semibold text-white bg-transparent hover:bg-gray-800 transition-colors duration-200"
        @click="emitNavigate('greenhouses')"
      >
        Теплицы
      </button>
      <button
        class="flex-1 h-full text-lg font-semibold text-white bg-transparent hover:bg-gray-800 transition-colors duration-200"
        @click="emitNavigate('crops')"
      >
        Культуры
      </button>
    </div>
    <div class="flex items-center h-full">
      <img
        src="/user_icon.png"
        alt="User Icon"
        class="w-16 h-16 rounded-full border-2 border-gray-500 shadow cursor-pointer"
        @click="emitLogout"
      />
    </div>
  </header>
</template>

<script setup lang="ts">
const emit = defineEmits(['logout', 'navigate'])
function emitLogout() {
  emit('logout')
}
function emitNavigate(page: string) {
  emit('navigate', page)
}
</script>

<script lang="ts">
export default {}
</script>

<style scoped>
header {
  min-width: 100vw;
}
</style>
