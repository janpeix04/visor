<script lang="ts">
	import type { LayerGroup, Map as LeafletMap, TileLayer } from 'leaflet';
	import { selectedMapLayer, type MapLayerId } from '#lib/stores/userPreferences.ts';

	let { map }: { map: LeafletMap } = $props();

	let layers = $state<Record<MapLayerId, TileLayer | LayerGroup>>();

	$effect(() => {
		let cancelled = false;
		let created: (TileLayer | LayerGroup)[] = [];

		async function load() {
			const L = await import('leaflet');
			if (cancelled) return;

			const osm = L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
				maxZoom: 19,
				attribution: '&copy; OpenStreetMap contributors'
			});
			const worldImagery = L.tileLayer(
				'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}',
				{ zIndex: 1, maxNativeZoom: 19, maxZoom: 22, attribution: 'Tiles &copy; Esri' }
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
			const ortho = L.layerGroup([worldImagery, icgcOrtho]);

			created = [osm, ortho];
			layers = { osm, ortho };
		}

		void load();

		return () => {
			cancelled = true;
			created.forEach((layer) => layer.remove());
			layers = undefined;
		};
	});

	$effect(() => {
		if (!layers) return;
		const active = layers[$selectedMapLayer];

		for (const layer of Object.values(layers)) {
			if (layer !== active && map.hasLayer(layer)) map.removeLayer(layer);
		}
		if (!map.hasLayer(active)) active.addTo(map);
	});
</script>
