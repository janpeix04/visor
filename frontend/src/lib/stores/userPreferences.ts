import { browser } from '$app/env';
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
		label: 'Map',
		image: '/layers/osm.png'
	},
	{
		id: 'ortho',
		label: 'Orthophoto',
		image: '/layers/ortho.png'
	}
] as const;

export type MapLayerId = (typeof mapLayers)[number]['id'];

export const selectedMapLayer = persistentWritable<MapLayerId>('selectedMapLayer', 'osm');
