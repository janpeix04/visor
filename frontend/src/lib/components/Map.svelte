<script lang="ts">
	import 'leaflet/dist/leaflet.css';
	import { onMount } from 'svelte';
	import type { Map as LeafletMap } from 'leaflet';
	import MapLayerControl from './MapLayerControl.svelte';
	import EquipmentLayer from './EquipmentLayer.svelte';

	let {
		center = [41.620039105798945, 2.005308068945188],
		zoom = 13
	}: {
		center?: [number, number];
		zoom?: number;
	} = $props();

	let container: HTMLDivElement;
	let map = $state<LeafletMap | undefined>();

	onMount(() => {
		let instance: LeafletMap | undefined;
		let cancelled = false;

		async function initializeMap() {
			const L = await import('leaflet');

			if (cancelled) return;

			instance = L.map(container).setView(center, zoom);

			map = instance;
		}

		initializeMap();

		return () => {
			cancelled = true;
			instance?.remove();
		};
	});
</script>

<div class="relative h-screen w-full">
	<div bind:this={container} class="h-full w-full"></div>

	{#if map}
		<MapLayerControl {map} />
		<EquipmentLayer {map} />
	{/if}
</div>
