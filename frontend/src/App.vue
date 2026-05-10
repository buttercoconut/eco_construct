<template>
  <div id="app">
    <EnvironmentImpactChart :data="impactData" />
  </div>
</template>
<script setup>
import { ref } from 'vue'
import EnvironmentImpactChart from './components/EnvironmentImpactChart.vue'
const impactData = ref([])
</script>
<style>
#app { font-family: Avenir, Helvetica, Arial, sans-serif; }
</style>