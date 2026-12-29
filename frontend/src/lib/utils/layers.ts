import { categoryLabels, categoryStyles } from '#lib/utils/equipments.ts';
import { temperatureBinLabel, temperatureBins } from '#lib/utils/temperatures.ts';
import { slopeBinLabel, slopeBins } from '#lib/utils/slopes.ts';
import { shadowBinLabel, shadowBins } from '#lib/utils/shadows.ts';
import { trafficColors, trafficLabels, type TrafficCategory } from '#lib/utils/stretches.ts';
import type { IconName } from '#lib/utils/icons.ts';
import type { EquipmentCategory } from '#lib/client/index.ts';
import type { SelectableSeason } from '#lib/stores/userPreferences.ts';
import { m } from '#lib/paraglide/messages.js';

/** A category without an icon is drawn as a line swatch. */
export type LayerCategory = { id: string; label: () => string; icon?: IconName; color: string };

export type Season = 'all-year' | 'winter' | 'summer';

export const seasonGroups: { id: Season; label: () => string }[] = [
	{ id: 'all-year', label: () => m.all_year() },
	{ id: 'winter', label: () => m.winter() },
	{ id: 'summer', label: () => m.summer() }
];

export type LayerDefinition = {
	id: string;
	label: () => string;
	season: Season;
	icon: IconName;
	categories: LayerCategory[];
};

export const layerDefinitions: LayerDefinition[] = [
	{
		id: 'equipments',
		season: 'all-year',
		label: () => m.facilities(),
		icon: 'pin',
		categories: Object.entries(categoryStyles).map(([id, { icon, color }]) => ({
			id,
			label: categoryLabels[id as EquipmentCategory],
			icon,
			color
		}))
	},
	{
		id: 'stretches',
		season: 'all-year',
		label: () => m.street_stretches(),
		icon: 'footprints',
		categories: Object.entries(trafficColors).map(([id, color]) => ({
			id,
			label: trafficLabels[id as TrafficCategory],
			color
		}))
	},
	{
		id: 'slope',
		season: 'all-year',
		label: () => m.slope(),
		icon: 'slope',
		categories: slopeBins.map((bin) => ({
			id: bin.id,
			label: () => slopeBinLabel(bin),
			color: bin.color
		}))
	},
	...(['winter', 'summer'] as const).flatMap((season) => [
		temperatureLayer(season),
		shadowLayer(season)
	])
];

function temperatureLayer(season: SelectableSeason): LayerDefinition {
	return {
		id: `temperature-${season}`,
		season,
		label: () => m.surface_temperature(),
		icon: 'thermometer',
		categories: temperatureBins[season].map((bin) => ({
			id: bin.id,
			label: () => temperatureBinLabel(season, bin),
			color: bin.color
		}))
	};
}

function shadowLayer(season: SelectableSeason): LayerDefinition {
	return {
		id: `shadow-${season}`,
		season,
		label: () => m.shadow(),
		icon: 'shadow',
		categories: shadowBins[season].map((bin) => ({
			id: bin.id,
			label: () => shadowBinLabel(season, bin),
			color: bin.color
		}))
	};
}
