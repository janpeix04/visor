<script lang="ts">
	import { mount, unmount } from 'svelte';
	import type { LayerGroup, Map as LeafletMap } from 'leaflet';
	import { stretchesGet } from '#lib/client/index.ts';
	import { trafficCategory, trafficColors } from '#lib/utils/stretches.ts';
	import {
		layerPreference,
		layerPreferences,
		selectedSeason
	} from '#lib/stores/userPreferences.ts';
	import StretchPopup from './StretchPopup.svelte';

	let { map }: { map: LeafletMap } = $props();

	let groups = $state<Record<string, LayerGroup>>({});

	$effect(() => {
		const season = $selectedSeason;
		let cancelled = false;
		const created: LayerGroup[] = [];

		async function load() {
			const [L, { data }] = await Promise.all([
				import('leaflet'),
				stretchesGet({ query: { season, limit: 5000 } })
			]);
			if (cancelled || !data) return;

			const renderer = L.canvas({ tolerance: 6 });
			const byCategory: Record<string, LayerGroup> = {};

			for (const stretch of data) {
				const category = trafficCategory(stretch);
				const latLngs = stretch.coordinates.map((line) =>
					line.map(([lng, lat]) => L.latLng(lat, lng))
				);

				// popups are mounted only while open
				let popup: ReturnType<typeof mount> | undefined;
				const line = L.polyline(latLngs, {
					renderer,
					color: trafficColors[category],
					weight: 3,
					opacity: 0.85
				})
					.bindPopup(
						() => {
							const content = document.createElement('div');
							popup = mount(StretchPopup, { target: content, props: { stretch } });
							return content;
						},
						{ maxWidth: 300 }
					)
					.on('popupclose', () => {
						if (popup) void unmount(popup);
						popup = undefined;
					});

				if (!byCategory[category]) {
					byCategory[category] = L.layerGroup();
					created.push(byCategory[category]);
				}
				line.addTo(byCategory[category]);
			}
			groups = byCategory;
		}

		void load();

		return () => {
			cancelled = true;
			created.forEach((group) => {
				group.eachLayer((layer) => layer.closePopup());
				group.remove();
			});
			groups = {};
		};
	});

	$effect(() => {
		const { visible: enabled, hiddenCategories } = layerPreference($layerPreferences, 'stretches');
		const hidden = new Set(hiddenCategories);

		for (const [category, group] of Object.entries(groups)) {
			const visible = enabled && !hidden.has(category);
			if (visible && !map.hasLayer(group)) group.addTo(map);
			else if (!visible && map.hasLayer(group)) group.remove();
		}
	});
</script>
