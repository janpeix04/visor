<script lang="ts">
	import type { LayerGroup, Map as LeafletMap } from 'leaflet';
	import { stretchesGet } from '#lib/client/index.ts';
	import { m } from '#lib/paraglide/messages.js';
	import {
		layerPreference,
		layerPreferences,
		selectedSeason,
		type SelectableSeason
	} from '#lib/stores/userPreferences.ts';
	import { formatShadow, shadowBin } from '#lib/utils/shadows.ts';

	let { map, season }: { map: LeafletMap; season: SelectableSeason } = $props();

	const layerId = $derived(`shadow-${season}`);
	const active = $derived($selectedSeason === season);

	let groups = $state<Record<string, LayerGroup>>({});

	$effect(() => {
		if (!active) return;
		const requested = season;
		let cancelled = false;
		const created: LayerGroup[] = [];

		async function load() {
			const [L, { data }] = await Promise.all([
				import('leaflet'),
				stretchesGet({ query: { season: requested, limit: 5000 } })
			]);
			if (cancelled || !data) return;

			// Nested in the overlay pane so it rotates with the map (leaflet-rotate), and
			// stacked below the stretch layer drawn in that same pane.
			const pane = map.getPane('shadow') ?? map.createPane('shadow', map.getPane('overlayPane'));
			pane.style.zIndex = '-1';
			const renderer = L.canvas({ pane: 'shadow', tolerance: 6 });
			const byBin: Record<string, LayerGroup> = {};

			for (const stretch of data) {
				if (stretch.shadow == null) continue;
				const bin = shadowBin(requested, stretch.shadow);
				const latLngs = stretch.coordinates.map((line) =>
					line.map(([lng, lat]) => L.latLng(lat, lng))
				);

				if (!byBin[bin.id]) {
					byBin[bin.id] = L.layerGroup();
					created.push(byBin[bin.id]);
				}
				L.polyline(latLngs, { renderer, color: bin.color, weight: 3, opacity: 1 })
					.bindTooltip(`${m.shadow()}: ${formatShadow(stretch.shadow)}`, {
						sticky: true
					})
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
