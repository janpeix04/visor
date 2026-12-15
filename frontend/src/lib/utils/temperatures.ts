import type { SelectableSeason } from '#lib/stores/userPreferences.ts';

/** Surface temperature classes: `below` is the exclusive upper bound (°C). */
export type TemperatureBin = { id: string; below: number; color: string };

// Cold to hot. The ranges differ a lot between seasons, so each has its own classes.
// Saturated enough to stand out on the map (no pale mid-tone).
const ramp = ['#2c7bb6', '#26a69a', '#fbc02d', '#f57c00', '#d32f2f'];

function bins(season: SelectableSeason, bounds: number[]): TemperatureBin[] {
	return [...bounds, Infinity].map((below, i) => ({
		id: `${season}-${i}`,
		below,
		color: ramp[i]
	}));
}

export const temperatureBins: Record<SelectableSeason, TemperatureBin[]> = {
	winter: bins('winter', [9.5, 10.5, 11.5, 12.5]),
	summer: bins('summer', [34, 37, 40, 42])
};

export function temperatureBin(season: SelectableSeason, value: number): TemperatureBin {
	const list = temperatureBins[season];
	return list.find((bin) => value < bin.below) ?? list[list.length - 1];
}

export function temperatureBinLabel(season: SelectableSeason, bin: TemperatureBin): string {
	const list = temperatureBins[season];
	const i = list.indexOf(bin);
	if (i === 0) return `< ${bin.below} °C`;
	if (bin.below === Infinity) return `≥ ${list[i - 1].below} °C`;
	return `${list[i - 1].below} – ${bin.below} °C`;
}

export const formatTemperature = (value: number) => `${value.toFixed(1)} °C`;
