import { defineConfig } from 'astro/config';
import svelte from '@astrojs/svelte';

export default defineConfig({
  integrations: [svelte()],
  site: 'https://luna-system.github.io',
  base: '/quantum-game-of-life',
});
