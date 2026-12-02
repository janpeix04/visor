<script lang="ts">
	import { healthCheckHealthcheckGet } from '#lib/client/sdk.gen.ts';
	import { onMount } from 'svelte';

	onMount(async () => {
		const { data, error } = await healthCheckHealthcheckGet();

		console.log(data);
	});
</script>

<h1>Welcome to SvelteKit</h1>
<p>Visit <a href="https://svelte.dev/docs/kit">svelte.dev/docs/kit</a> to read the documentation</p>
