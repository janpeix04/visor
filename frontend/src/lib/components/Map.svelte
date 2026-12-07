<script lang="ts">
	import 'leaflet/dist/leaflet.css';
	import { onMount } from 'svelte';
	import type { Map as LeafletMap } from 'leaflet';

	let { center = [51.505, -0.09], zoom = 13 }: { center?: [number, number]; zoom?: number } =
		$props();

	let container: HTMLDivElement;

	onMount(() => {
		let map: LeafletMap;

		(async () => {
			const L = await import('leaflet');
			map = L.map(container).setView(center, zoom);

			L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
				maxZoom: 19,
				attribution: '&copy; <a href="http://www.openstreetmap.org/copyright">OpenStreetMap</a>'
			}).addTo(map);
		})();

		return () => map?.remove();
	});
</script>

<div bind:this={container} class="h-screen w-full"></div>
