import { browser } from '$app/env';
import { m } from '#lib/paraglide/messages.js';
import { writable, type Writable } from 'svelte/store';

function persistentWritable<T>(key: string, initial: T): Writable<T> {
	const store = writable<T>(initial, (set: (value: T) => void) => {
		if (!browser) return;

		const json = localStorage.getItem(key);
		if (json !== null) {
			set(JSON.parse(json) as T);
		}

		const unsubscribe: () => void = store.subscribe((value: T) => {
			localStorage.setItem(key, JSON.stringify(value));
		});

		return unsubscribe;
	});

	return store;
}

export const mapLayers = [
	{
		id: 'osm',
		label: () => m.map(),
		image: '/layers/osm.png'
	},
	{
		id: 'ortho',
		label: () => m.orthophoto(),
		image: '/layers/ortho.png'
	}
] as const;

export type MapLayerId = (typeof mapLayers)[number]['id'];

export const selectedMapLayer = persistentWritable<MapLayerId>('selectedMapLayer', 'osm');

export const selectableSeasons = ['winter', 'summer'] as const;

export type SelectableSeason = (typeof selectableSeasons)[number];

export const selectedSeason = persistentWritable<SelectableSeason>('selectedSeason', 'winter');

export type LayerPreference = { visible: boolean; hiddenCategories: string[] };

const defaultLayerPreference: LayerPreference = { visible: true, hiddenCategories: [] };

export const layerPreferences = persistentWritable<Record<string, LayerPreference>>(
	'layerPreferences',
	{}
);

export function layerPreference(
	preferences: Record<string, LayerPreference>,
	layerId: string
): LayerPreference {
	return preferences[layerId] ?? defaultLayerPreference;
}

function updateLayer(layerId: string, change: (current: LayerPreference) => LayerPreference) {
	layerPreferences.update((all) => ({ ...all, [layerId]: change(layerPreference(all, layerId)) }));
}

export function setLayerVisible(layerId: string, visible: boolean) {
	updateLayer(layerId, (c) => ({ ...c, visible }));
}

export function toggleLayerCategory(layerId: string, categoryId: string) {
	updateLayer(layerId, (c) => ({
		...c,
		hiddenCategories: c.hiddenCategories.includes(categoryId)
			? c.hiddenCategories.filter((id) => id !== categoryId)
			: [...c.hiddenCategories, categoryId]
	}));
}

export function setLayerHiddenCategories(layerId: string, hiddenCategories: string[]) {
	updateLayer(layerId, (c) => ({ ...c, hiddenCategories }));
}
