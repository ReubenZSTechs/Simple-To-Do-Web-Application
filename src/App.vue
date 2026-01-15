<script setup>
import { RouterLink, RouterView } from 'vue-router'
</script>

<template>
  <router-view />
</template>

<script>
export default {
  name: 'App',
}
</script>

<style scoped>
html,
body,
#app {
  margin: 0;
  padding: 0;
  height: 100%;
  width: 100%;
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
}
</style>
