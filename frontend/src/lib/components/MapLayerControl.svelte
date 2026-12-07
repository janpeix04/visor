<script lang="ts">
	import type { LayerGroup, Map as LeafletMap, TileLayer } from 'leaflet';
	import Icon from './Icon.svelte';
	import {
		mapLayers as layers,
		selectedMapLayer,
		type MapLayerId
	} from '#lib/stores/userPreferences.ts';

	let { map }: { map: LeafletMap } = $props();

	const selected = $derived($selectedMapLayer);
	let open = $state(false);
	let root = $state<HTMLElement>();

	let osmLayer: TileLayer;
	let orthoLayer: LayerGroup;

	const initializeLayer = async () => {
		const L = await import('leaflet');
		osmLayer = L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
			maxZoom: 19,
			attribution: '&copy; OpenStreetMap contributors'
		});
		const worldImagery = L.tileLayer(
			'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}',
			{
				zIndex: 1,
				maxNativeZoom: 19,
				maxZoom: 22,
				attribution: 'Tiles &copy; Esri'
			}
		);
		const icgcOrtho = L.tileLayer.wms(
			'https://geoserveis.icgc.cat/servei/catalunya/orto-territorial/wms',
			{
				layers: 'ortofoto_color_vigent',
				format: 'image/png',
				transparent: true,
				version: '1.3.0',
				zIndex: 2,
				maxZoom: 22,
				bounds: L.latLngBounds([40.5, 0.15], [42.9, 3.35]),
				attribution: 'ICGC'
			}
		);
		orthoLayer = L.layerGroup([worldImagery, icgcOrtho]);
		applyLayer(selected);
	};

	function applyLayer(layer: MapLayerId) {
		if (!osmLayer || !orthoLayer) return;

		if (map.hasLayer(osmLayer)) map.removeLayer(osmLayer);
		if (map.hasLayer(orthoLayer)) map.removeLayer(orthoLayer);

		if (layer === 'ortho') {
			orthoLayer.addTo(map);
		} else {
			osmLayer.addTo(map);
		}
	}

	function changeLayer(layer: MapLayerId) {
		applyLayer(layer);
		selectedMapLayer.set(layer);
	}

	$effect(() => {
		if (!map) return;
		initializeLayer();
	});
</script>

<svelte:window
	onclick={(e) => {
		if (open && root && !root.contains(e.target as Node)) open = false;
	}}
	onkeydown={(e) => {
		if (e.key === 'Escape') open = false;
	}}
/>

<div
	bind:this={root}
	class="absolute top-4 right-4 z-1000"
	role="group"
	onmouseenter={() => (open = true)}
	onmouseleave={() => (open = false)}
>
	{#if open}
		<div
			class="flex gap-2 rounded-xl bg-white p-2 shadow-lg"
			role="radiogroup"
			aria-label="Map layers"
		>
			{#each layers as layer (layer.id)}
				{@const active = selected === layer.id}
				<button
					type="button"
					role="radio"
					aria-checked={active}
					class="group flex cursor-pointer flex-col items-center gap-1 focus-visible:outline-none"
					onclick={() => {
						changeLayer(layer.id);
						open = false;
					}}
				>
					<span
						class="block h-14 w-14 overflow-hidden rounded-lg border-2 transition-colors group-focus-visible:ring-2 group-focus-visible:ring-blue-500 {active
							? 'border-blue-600'
							: 'border-transparent group-hover:border-gray-300'}"
					>
						<img src={layer.image} alt="" class="h-full w-full object-cover" draggable="false" />
					</span>
					<span
						class="text-[11px] leading-none {active
							? 'font-semibold text-blue-600'
							: 'text-gray-700'}"
					>
						{layer.label}
					</span>
				</button>
			{/each}
		</div>
	{:else}
		<button
			type="button"
			class="flex h-12 w-12 cursor-pointer items-center justify-center rounded-xl bg-white text-gray-700 shadow-lg transition-colors hover:bg-gray-50 focus-visible:ring-2 focus-visible:ring-blue-500 focus-visible:outline-none"
			aria-label="Map layers"
			aria-expanded={open}
			onclick={() => (open = true)}
		>
			<Icon name="layers" />
		</button>
	{/if}
</div>
