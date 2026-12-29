<script lang="ts">
	import type { StretchPublic } from '#lib/client/index.ts';
	import { m } from '#lib/paraglide/messages.js';
	import {
		directionLabels,
		ownerLabels,
		stretchTypeLabels,
		surfaceLabels,
		trafficCategory,
		trafficColors,
		trafficLabels
	} from '#lib/utils/stretches.ts';
	import { formatElevation, formatSlope } from '#lib/utils/slopes.ts';
	import { formatTemperature } from '#lib/utils/temperatures.ts';
	import { formatShadow } from '#lib/utils/shadows.ts';
	import Icon from './Icon.svelte';

	let { stretch }: { stretch: StretchPublic } = $props();

	const category = $derived(trafficCategory(stretch));
</script>

<div class="w-64 space-y-2 text-sm text-gray-700">
	<div>
		<span
			class="inline-block rounded-full px-2 py-0.5 text-[11px] font-semibold text-white"
			style:background-color={trafficColors[category]}
		>
			{trafficLabels[category]()}
		</span>
		<h3 class="mt-1 text-base leading-tight font-semibold text-gray-900">{m.street_stretch()}</h3>
		<p class="text-xs text-gray-500">{stretchTypeLabels[stretch.type]()}</p>
	</div>

	<ul class="space-y-1">
		<li class="flex gap-2">
			<Icon name="layers" class="mt-0.5 h-4 w-4 shrink-0 text-gray-400" />
			<span>{surfaceLabels[stretch.surface]()}</span>
		</li>
		<li class="flex gap-2">
			<Icon name="arrows" class="mt-0.5 h-4 w-4 shrink-0 text-gray-400" />
			<span>{directionLabels[stretch.direction]()}</span>
		</li>
		{#if stretch.lanes}
			<li class="flex gap-2">
				<Icon name="lanes" class="mt-0.5 h-4 w-4 shrink-0 text-gray-400" />
				<span>{m.lanes_count({ count: stretch.lanes })}</span>
			</li>
		{/if}
		{#if stretch.temperature != null}
			<li class="flex gap-2">
				<Icon name="thermometer" class="mt-0.5 h-4 w-4 shrink-0 text-gray-400" />
				<span>{m.surface_temperature()}: {formatTemperature(stretch.temperature)}</span>
			</li>
		{/if}
		{#if stretch.shadow != null}
			<li class="flex gap-2">
				<Icon name="shadow" class="mt-0.5 h-4 w-4 shrink-0 text-gray-400" />
				<span>{m.shadow()}: {formatShadow(stretch.shadow)}</span>
			</li>
		{/if}
		{#if stretch.mean_slope != null}
			<li class="flex gap-2">
				<Icon name="slope" class="mt-0.5 h-4 w-4 shrink-0 text-gray-400" />
				<span>
					{m.mean_slope()}: {formatSlope(stretch.mean_slope)}
					{#if stretch.elevation_difference != null}
						({m.elevation_difference()}: {formatElevation(stretch.elevation_difference)})
					{/if}
				</span>
			</li>
		{/if}
		{#if stretch.owner}
			<li class="flex gap-2">
				<Icon name="landmark" class="mt-0.5 h-4 w-4 shrink-0 text-gray-400" />
				<span>{ownerLabels[stretch.owner]()}</span>
			</li>
		{/if}
	</ul>
</div>
