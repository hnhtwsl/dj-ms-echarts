<script setup>
import { ref, onMounted } from 'vue'
import { getUser } from '../api'

defineProps({
  msg: String,
})

const count = ref(0)
const user = ref(null)

onMounted(async () => {
  try {
    const res = await getUser()
    if (res && res.data) {
      user.value = res.data.data || res.data
    }
  } catch (e) {
    console.error('getUser failed', e)
  }
})
</script>

<template>
  <h1>{{ msg }}</h1>

  <div class="card">
    <button type="button" @click="count++">count is {{ count }}</button>
    <p>
      Edit
      <code>components/HelloWorld.vue</code> to test HMR
    </p>
  </div>

  <div class="card" v-if="user">
    <h3>Mock User</h3>
    <p>Id: {{ user.id }}</p>
    <p>Name: {{ user.name }}</p>
    <p>Age: {{ user.age }}</p>
  </div>

  <p>
    Check out
    <a href="https://vuejs.org/guide/quick-start.html#local" target="_blank"
      >create-vue</a
    >, the official Vue + Vite starter
  </p>
  <p>
    Learn more about IDE Support for Vue in the
    <a
      href="https://vuejs.org/guide/scaling-up/tooling.html#ide-support"
      target="_blank"
      >Vue Docs Scaling up Guide</a
    >.
  </p>
  <p class="read-the-docs">Click on the Vite and Vue logos to learn more</p>
</template>

<style scoped>
.read-the-docs {
  color: #888;
}
</style>
