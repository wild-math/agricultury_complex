<template>
  <div
    class="flex items-center justify-center min-h-screen bg-gradient-to-br from-gray-900 to-gray-700"
  >
    <form
      @submit.prevent="handleLogin"
      class="bg-white rounded-xl shadow-xl p-8 w-full max-w-sm flex flex-col gap-6"
    >
      <h2 class="text-2xl font-bold text-center mb-4">Авторизация</h2>
      <input
        v-model="login"
        type="text"
        placeholder="Логин"
        class="border-b border-gray-400 focus:outline-none focus:border-blue-500 px-2 py-3 text-lg"
      />
      <input
        v-model="password"
        type="password"
        placeholder="Пароль"
        class="border-b border-gray-400 focus:outline-none focus:border-blue-500 px-2 py-3 text-lg"
      />
      <button
        type="submit"
        class="bg-blue-600 text-white py-3 rounded-lg font-semibold hover:bg-blue-700 transition-colors duration-200"
      >
        Войти
      </button>
      <p v-if="error" class="text-red-500 text-center">{{ error }}</p>
    </form>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
const login = ref('')
const password = ref('')
const error = ref('')
const emit = defineEmits(['login-success'])

async function handleLogin() {
  error.value = ''
  try {
    const response = await fetch('http://localhost:5000/api/login', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ login: login.value, password: password.value }),
    })
    const data = await response.json()
    if (data.success) {
      localStorage.setItem('role', data.role)
      localStorage.setItem('username', login.value)
      emit('login-success')
    } else {
      error.value = data.error || 'Неверный логин или пароль'
    }
  } catch (e) {
    error.value = 'Ошибка соединения с сервером'
  }
}
</script>

<script lang="ts">
export default {}
</script>

<style scoped>
form {
  min-width: 300px;
}
</style>
