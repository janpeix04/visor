import type {
	AllowedTraffic,
	StretchOwner,
	StretchPublic,
	StretchType,
	SurfaceType,
	TrafficDirection
} from '#lib/client/index.ts';
import { m } from '#lib/paraglide/messages.js';

/** Stretches are grouped by the traffic they allow; null means "unknown". */
export type TrafficCategory = AllowedTraffic | 'unknown';

export function trafficCategory(stretch: StretchPublic): TrafficCategory {
	return stretch.allowed_traffic ?? 'unknown';
}

export const trafficColors: Record<TrafficCategory, string> = {
	'Solo peatón': '#16a34a',
	'Peatón+bici': '#0d9488',
	'Peatón+bici+vehículo': '#2563eb',
	'Solo vehículo': '#dc2626',
	unknown: '#9ca3af'
};

export const trafficLabels: Record<TrafficCategory, () => string> = {
	'Solo peatón': () => m.traffic_pedestrian_only(),
	'Peatón+bici': () => m.traffic_pedestrian_bicycle(),
	'Peatón+bici+vehículo': () => m.traffic_pedestrian_bicycle_vehicle(),
	'Solo vehículo': () => m.traffic_vehicle_only(),
	unknown: () => m.unknown()
};

export const stretchTypeLabels: Record<StretchType, () => string> = {
	Troncal: () => m.stretch_trunk(),
	Nudo: () => m.stretch_junction(),
	Rotonda: () => m.stretch_roundabout()
};

export const surfaceLabels: Record<SurfaceType, () => string> = {
	Pavimentado: () => m.surface_paved(),
	'Tratamiento superficial': () => m.surface_treated(),
	'Sin tratamiento superficial': () => m.surface_untreated()
};

export const directionLabels: Record<TrafficDirection, () => string> = {
	Doble: () => m.two_way(),
	Único: () => m.one_way()
};

export const ownerLabels: Record<StretchOwner, () => string> = {
	Ayuntamiento: () => m.owner_town_council(),
	'Diputación Provincial': () => m.owner_provincial_council(),
	'Comunidad Autónoma': () => m.owner_autonomous_community(),
	'Administración General del Estado': () => m.owner_state()
};
