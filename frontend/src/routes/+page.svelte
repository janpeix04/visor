<script lang="ts">
	import { healthCheckHealthcheckGet } from '#lib/client/sdk.gen.ts';
	import { onMount } from 'svelte';
	import Map from '#lib/components/Map.svelte';
	import { m } from '#lib/paraglide/messages.js';
	import { locales, localizeHref, setLocale } from '#lib/paraglide/runtime.js';

	onMount(async () => {
		const { data, error } = await healthCheckHealthcheckGet();

		console.log(data);
	});
</script>



<Map />
