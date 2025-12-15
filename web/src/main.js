import { createApp } from 'vue'
import './style.css'
import App from './App.vue'

if (import.meta.env.DEV) {
	import('./mock')
}

createApp(App).mount('#app')
