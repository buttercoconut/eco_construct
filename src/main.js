import { createApp } from 'vue';
import App from './App.vue';
import axios from 'axios';

// Set global axios defaults if needed
axios.defaults.baseURL = process.env.VUE_APP_API_BASE || 'http://localhost:8000/api';

createApp(App).mount('#app');
