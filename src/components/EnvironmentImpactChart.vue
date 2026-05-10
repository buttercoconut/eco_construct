<template>
  <div class="environment-impact-chart">
    <h2>환경 영향 분석 차트</h2>
    <canvas id="impactChart" width="400" height="200"></canvas>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { fetchEnvironmentImpact } from '@/api/environment_impact';
import { Chart, registerables } from 'chart.js';

Chart.register(...registerables);

const impactData = ref(null);

const renderChart = () => {
  const ctx = document.getElementById('impactChart').getContext('2d');
  const data = {
    labels: impactData.value?.months || [],
    datasets: [
      {
        label: 'CO2 Emission (kg CO2e)',
        data: impactData.value?.co2 || [],
        backgroundColor: 'rgba(54, 162, 235, 0.5)',
        borderColor: 'rgba(54, 162, 235, 1)',
        borderWidth: 1,
      },
      {
        label: 'Energy Consumption (kWh)',
        data: impactData.value?.energy || [],
        backgroundColor: 'rgba(255, 206, 86, 0.5)',
        borderColor: 'rgba(255, 206, 86, 1)',
        borderWidth: 1,
      },
    ],
  };

  new Chart(ctx, {
    type: 'bar',
    data,
    options: {
      responsive: true,
      scales: {
        y: {
          beginAtZero: true,
        },
      },
    },
  });
};

onMounted(async () => {
  const data = await fetchEnvironmentImpact();
  impactData.value = data;
  renderChart();
});
</script>

<style scoped>
.environment-impact-chart {
  max-width: 600px;
  margin: auto;
}
</style>
