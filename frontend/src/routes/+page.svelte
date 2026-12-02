<script lang="ts">
	import { healthCheckHealthcheckGet } from '#lib/client/sdk.gen.ts';
	import { onMount } from 'svelte';
	import { m } from '#lib/paraglide/messages.js';
	import { locales, localizeHref, setLocale } from '#lib/paraglide/runtime.js';

	onMount(async () => {
		const { data, error } = await healthCheckHealthcheckGet();

		console.log(data);
	});
</script>

<h1>{m.hello_world({ name: 'Visor' })}</h1>

<nav>
	{#each locales as locale}
		<a href={localizeHref('/', { locale })} onclick={() => setLocale(locale)}>{locale}</a>
	{/each}
</nav>

<p>Visit <a href="https://svelte.dev/docs/kit">svelte.dev/docs/kit</a> to read the documentation</p>
