<script lang="ts">
	import { mount, unmount } from 'svelte';
	import type { LayerGroup, Map as LeafletMap } from 'leaflet';
	import { equipmentsGet, type EquipmentPublic } from '#lib/client/index.ts';
	import { categoryStyles } from '#lib/utils/equipments.ts';
	import {
		layerPreference,
		layerPreferences,
		selectedSeason
	} from '#lib/stores/userPreferences.ts';
	import EquipmentPopup from './EquipmentPopup.svelte';
	import { icons } from '#lib/utils/icons.ts';

	let { map }: { map: LeafletMap } = $props();

	let groups = $state<Record<string, LayerGroup>>({});

	function markerHtml(equipment: EquipmentPublic) {
		const { icon, color } = categoryStyles[equipment.category];
		return `<div class="flex h-8 w-8 items-center justify-center rounded-full border-2 border-white shadow-md" style="background-color: ${color}">
			<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="h-4 w-4">${icons[icon]}</svg>
		</div>`;
	}

	$effect(() => {
		const season = $selectedSeason;
		let cancelled = false;
		const popups: ReturnType<typeof mount>[] = [];
		const created: LayerGroup[] = [];

		async function load() {
			const [L, { data }] = await Promise.all([
				import('leaflet'),
				equipmentsGet({ query: { season, limit: 1000 } })
			]);
			if (cancelled || !data) return;

			const byCategory: Record<string, LayerGroup> = {};
			for (const equipment of data) {
				const content = document.createElement('div');
				popups.push(mount(EquipmentPopup, { target: content, props: { equipment } }));

				const marker = L.marker([equipment.latitude, equipment.longitude], {
					title: equipment.name,
					icon: L.divIcon({
						html: markerHtml(equipment),
						className: '',
						iconSize: [32, 32],
						iconAnchor: [16, 16],
						popupAnchor: [0, -16]
					})
				}).bindPopup(content, { maxWidth: 300 });

				if (!byCategory[equipment.category]) {
					byCategory[equipment.category] = L.layerGroup();
					created.push(byCategory[equipment.category]);
				}
				marker.addTo(byCategory[equipment.category]);
			}
			groups = byCategory;
		}

		void load();

		return () => {
			cancelled = true;
			created.forEach((group) => group.remove());
			popups.forEach((popup) => void unmount(popup));
			groups = {};
		};
	});

	$effect(() => {
		const { visible: enabled, hiddenCategories } = layerPreference($layerPreferences, 'equipments');
		const hidden = new Set(hiddenCategories);

		for (const [category, group] of Object.entries(groups)) {
			const visible = enabled && !hidden.has(category);
			if (visible && !map.hasLayer(group)) group.addTo(map);
			else if (!visible && map.hasLayer(group)) group.remove();
		}
	});
</script>
