<script lang="ts">
	import type { LayerGroup, Map as LeafletMap } from 'leaflet';
	import { stretchesGet } from '#lib/client/index.ts';
	import { m } from '#lib/paraglide/messages.js';
	import { layerPreference, layerPreferences } from '#lib/stores/userPreferences.ts';
	import { formatSlope, slopeBin } from '#lib/utils/slopes.ts';

	let { map }: { map: LeafletMap } = $props();

	const layerId = 'slope';

	let groups = $state<Record<string, LayerGroup>>({});

	$effect(() => {
		let cancelled = false;
		const created: LayerGroup[] = [];

		async function load() {
			const [L, { data }] = await Promise.all([
				import('leaflet'),
				stretchesGet({ query: { limit: 5000 } })
			]);
			if (cancelled || !data) return;

			// Nested in the overlay pane so it rotates with the map (leaflet-rotate), and
			// stacked below the stretch layer drawn in that same pane.
			const pane = map.getPane('slope') ?? map.createPane('slope', map.getPane('overlayPane'));
			pane.style.zIndex = '-1';
			const renderer = L.canvas({ pane: 'slope', tolerance: 6 });
			const byBin: Record<string, LayerGroup> = {};

			for (const stretch of data) {
				if (stretch.mean_slope == null) continue;
				const bin = slopeBin(stretch.mean_slope);
				const latLngs = stretch.coordinates.map((line) =>
					line.map(([lng, lat]) => L.latLng(lat, lng))
				);

				if (!byBin[bin.id]) {
					byBin[bin.id] = L.layerGroup();
					created.push(byBin[bin.id]);
				}
				L.polyline(latLngs, { renderer, color: bin.color, weight: 3, opacity: 1 })
					.bindTooltip(`${m.mean_slope()}: ${formatSlope(stretch.mean_slope)}`, { sticky: true })
					.addTo(byBin[bin.id]);
			}
			groups = byBin;
		}

		void load();

		return () => {
			cancelled = true;
			created.forEach((group) => group.remove());
			groups = {};
		};
	});

	$effect(() => {
		const { visible: enabled, hiddenCategories } = layerPreference($layerPreferences, layerId);
		const hidden = new Set(hiddenCategories);

		for (const [binId, group] of Object.entries(groups)) {
			const visible = enabled && !hidden.has(binId);
			if (visible && !map.hasLayer(group)) group.addTo(map);
			else if (!visible && map.hasLayer(group)) group.remove();
		}
	});
</script>
