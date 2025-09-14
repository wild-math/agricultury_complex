<script setup lang="ts">
import { ref, computed } from 'vue'
import AppHeader from './components/AppHeader.vue'
import AuthScreen from './components/AuthScreen.vue'
import TasksScreen from './components/TasksScreen.vue'
import GreenhousesScreen from './components/GreenhousesScreen.vue'
import CropsScreen from './components/CropsScreen.vue'

const loggedIn = ref(false)
const currentPage = ref('tasks')

function handleLogout() {
  loggedIn.value = false
  localStorage.removeItem('role')
  currentPage.value = 'tasks'
}

function handleNavigate(page: string) {
  currentPage.value = page
}

const getCurrentScreen = computed(() => {
  if (currentPage.value === 'tasks') return TasksScreen
  if (currentPage.value === 'greenhouses') return GreenhousesScreen
  if (currentPage.value === 'crops') return CropsScreen
  return TasksScreen
})
</script>

<template>
  <AuthScreen v-if="!loggedIn" @login-success="loggedIn = true" />
  <div v-else>
    <AppHeader @logout="handleLogout" @navigate="handleNavigate" />
    <component :is="getCurrentScreen" />
  </div>
</template>

<style scoped></style>
<style scoped>
header {
  min-width: 100vw;
}
</style>
