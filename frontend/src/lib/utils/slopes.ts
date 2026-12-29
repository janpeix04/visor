/** Mean slope classes: `below` is the exclusive upper bound (%). */
export type SlopeBin = { id: string; below: number; color: string };

// Flat to steep.
const ramp = ['#2e7d32', '#9ccc65', '#fbc02d', '#f57c00', '#c62828'];
const bounds = [3, 5, 8, 12];

export const slopeBins: SlopeBin[] = [...bounds, Infinity].map((below, i) => ({
	id: `slope-${i}`,
	below,
	color: ramp[i]
}));

export function slopeBin(value: number): SlopeBin {
	return slopeBins.find((bin) => value < bin.below) ?? slopeBins[slopeBins.length - 1];
}

export function slopeBinLabel(bin: SlopeBin): string {
	const i = slopeBins.indexOf(bin);
	if (i === 0) return `< ${bin.below} %`;
	if (bin.below === Infinity) return `≥ ${slopeBins[i - 1].below} %`;
	return `${slopeBins[i - 1].below} – ${bin.below} %`;
}

export const formatSlope = (value: number) => `${value.toFixed(1)} %`;
export const formatElevation = (value: number) => `${value > 0 ? '+' : ''}${value.toFixed(1)} m`;
