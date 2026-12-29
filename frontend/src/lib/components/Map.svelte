<script lang="ts">
	import 'leaflet/dist/leaflet.css';
	import { onMount } from 'svelte';
	import type { Map as LeafletMap } from 'leaflet';
	import { m } from '#lib/paraglide/messages.js';
	import Icon from './Icon.svelte';
	import Sidebar from './Sidebar.svelte';
	import BaseMapLayer from './BaseMapLayer.svelte';
	import EquipmentLayer from './EquipmentLayer.svelte';
	import StretchLayer from './StretchLayer.svelte';
	import SlopeLayer from './SlopeLayer.svelte';
	import ShadowLayer from './ShadowLayer.svelte';
	import TemperatureLayer from './TemperatureLayer.svelte';

	let {
		center = [41.620039105798945, 2.005308068945188],
		zoom = 13,
		title = m.matadepera(),
		subtitle = m.mobility_and_accessibility_management()
	}: {
		center?: [number, number];
		zoom?: number;
		title?: string;
		subtitle?: string;
	} = $props();

	let container: HTMLDivElement;
	let map = $state<LeafletMap | undefined>();
	let sidebarOpen = $state(false);

	onMount(() => {
		let instance: LeafletMap | undefined;
		let cancelled = false;

		async function initializeMap() {
			const L = await import('leaflet');
			await import('leaflet-rotate');

			if (cancelled) return;

			instance = L.map(container, {
				zoomControl: false,
				rotate: true,
				rotateControl: false,
				touchRotate: true,
				pitchDrag: false,
				shiftKeyRotate: false
			}).setView(center, zoom);
			L.control
				.zoom({
					position: 'topright',
					zoomInTitle: m.zoom_in(),
					zoomOutTitle: m.zoom_out()
				})
				.addTo(instance);
			const compass = L.control
				.rotate({ position: 'topright', closeOnZeroBearing: false, visualizePitch: false })
				.addTo(instance);
			const compassLink = compass.getContainer()?.querySelector('a');
			compassLink?.setAttribute(
				'title',
				m.compass_click_to_reset_to_north_drag_to_rotate_the_map()
			);
			compassLink?.setAttribute(
				'aria-label',
				m.compass_click_to_reset_to_north_drag_to_rotate_the_map()
			);

			L.control
				.scale({ position: 'bottomleft', maxWidth: 140, metric: true, imperial: false })
				.addTo(instance);

			map = instance;
		}

		initializeMap();

		return () => {
			cancelled = true;
			instance?.remove();
		};
	});
</script>

<div class="flex h-screen w-full overflow-hidden">
	<Sidebar open={sidebarOpen} {title} {subtitle} onclose={() => (sidebarOpen = false)} />
	<div class="relative min-w-0 flex-1">
		<div bind:this={container} class="h-full w-full"></div>

		<button
			type="button"
			class="absolute top-4 left-4 z-1000 flex h-11 w-11 cursor-pointer items-center justify-center rounded-xl bg-white text-gray-700 shadow-lg transition-[transform,background-color] duration-200 ease-out hover:bg-gray-50 {sidebarOpen
				? 'md:translate-x-82.5'
				: ''} focus-visible:ring-2 focus-visible:ring-blue-500 focus-visible:outline-none"
			aria-label={m.toggle_layers_panel()}
			aria-expanded={sidebarOpen}
			onclick={() => (sidebarOpen = !sidebarOpen)}
		>
			<Icon name="layers" class="h-5 w-5" />
		</button>

		{#if map}
			<BaseMapLayer {map} />
			<TemperatureLayer {map} season="winter" />
			<TemperatureLayer {map} season="summer" />
			<ShadowLayer {map} season="winter" />
			<ShadowLayer {map} season="summer" />
			<SlopeLayer {map} />
			<StretchLayer {map} />
			<EquipmentLayer {map} />
		{/if}
	</div>
</div>
