import type { SelectableSeason } from '#lib/stores/userPreferences.ts';

/** Shadow classes: `below` is the exclusive upper bound (% of the stretch in shadow). */
export type ShadowBin = { id: string; below: number; color: string };

// Sunny to shaded. Winter shadows are much longer, so each season has its own classes.
const ramp = ['#fdd835', '#ffb74d', '#90a4ae', '#5c6bc0', '#283593'];

function bins(season: SelectableSeason, bounds: number[]): ShadowBin[] {
	return [...bounds, Infinity].map((below, i) => ({
		id: `shadow-${season}-${i}`,
		below,
		color: ramp[i]
	}));
}

export const shadowBins: Record<SelectableSeason, ShadowBin[]> = {
	winter: bins('winter', [40, 55, 63, 70]),
	summer: bins('summer', [3, 8, 13, 17])
};

export function shadowBin(season: SelectableSeason, value: number): ShadowBin {
	const list = shadowBins[season];
	return list.find((bin) => value < bin.below) ?? list[list.length - 1];
}

export function shadowBinLabel(season: SelectableSeason, bin: ShadowBin): string {
	const list = shadowBins[season];
	const i = list.indexOf(bin);
	if (i === 0) return `< ${bin.below} %`;
	if (bin.below === Infinity) return `≥ ${list[i - 1].below} %`;
	return `${list[i - 1].below} – ${bin.below} %`;
}

export const formatShadow = (value: number) => `${value.toFixed(1)} %`;
