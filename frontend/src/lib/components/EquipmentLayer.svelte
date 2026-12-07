<script lang="ts">
	import { mount, unmount } from 'svelte';
	import type { LayerGroup, Map as LeafletMap } from 'leaflet';
	import { equipmentsGet, type EquipmentPublic } from '#lib/client/index.ts';
	import { categoryStyles } from '#lib/utils/equipments.ts';
	import EquipmentPopup from './EquipmentPopup.svelte';
	import { icons } from '#lib/utils/icons.ts';

	let { map }: { map: LeafletMap } = $props();

	function markerHtml(equipment: EquipmentPublic) {
		const { icon, color } = categoryStyles[equipment.category];
		return `<div class="flex h-8 w-8 items-center justify-center rounded-full border-2 border-white shadow-md" style="background-color: ${color}">
			<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="h-4 w-4">${icons[icon]}</svg>
		</div>`;
	}

	$effect(() => {
		let cancelled = false;
		const popups: ReturnType<typeof mount>[] = [];
		let layer: LayerGroup | undefined;

		async function load() {
			const [L, { data }] = await Promise.all([
				import('leaflet'),
				equipmentsGet({ query: { limit: 1000 } })
			]);
			if (cancelled || !data) return;

			layer = L.layerGroup(
				data.map((equipment) => {
					const content = document.createElement('div');
					popups.push(mount(EquipmentPopup, { target: content, props: { equipment } }));

					return L.marker([equipment.latitude, equipment.longitude], {
						title: equipment.name,
						icon: L.divIcon({
							html: markerHtml(equipment),
							className: '',
							iconSize: [32, 32],
							iconAnchor: [16, 16],
							popupAnchor: [0, -16]
						})
					}).bindPopup(content, { maxWidth: 300 });
				})
			).addTo(map);
		}

		void load();

		return () => {
			cancelled = true;
			layer?.remove();
			popups.forEach((popup) => void unmount(popup));
		};
	});
</script>
