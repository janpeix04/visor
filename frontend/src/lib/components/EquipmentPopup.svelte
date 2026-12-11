<script lang="ts">
	import type { EquipmentPublic } from '#lib/client/index.ts';
	import { categoryLabels, categoryStyles, typeLabels } from '#lib/utils/equipments.ts';
	import Icon from './Icon.svelte';

	let { equipment }: { equipment: EquipmentPublic } = $props();

	const style = $derived(categoryStyles[equipment.category]);
</script>

<div class="w-64 space-y-2 text-sm text-gray-700">
	<div>
		<span
			class="inline-block rounded-full px-2 py-0.5 text-[11px] font-semibold text-white"
			style:background-color={style.color}
		>
			{categoryLabels[equipment.category]()}
		</span>
		<h3 class="mt-1 text-base leading-tight font-semibold text-gray-900">{equipment.name}</h3>
		<p class="text-xs text-gray-500">{typeLabels[equipment.type]()}</p>
	</div>

	<ul class="space-y-1">
		<li class="flex gap-2">
			<Icon name="pin" class="mt-0.5 h-4 w-4 shrink-0 text-gray-400" />
			<span>{equipment.address}</span>
		</li>
		{#if equipment.schedule}
			<li class="flex gap-2">
				<Icon name="clock" class="mt-0.5 h-4 w-4 shrink-0 text-gray-400" />
				<span>{equipment.schedule}</span>
			</li>
		{/if}
		{#if equipment.phone}
			<li class="flex gap-2">
				<Icon name="phone" class="mt-0.5 h-4 w-4 shrink-0 text-gray-400" />
				<a href="tel:{equipment.phone}" class="text-blue-600 hover:underline">{equipment.phone}</a>
			</li>
		{/if}
		{#if equipment.email}
			<li class="flex gap-2">
				<Icon name="mail" class="mt-0.5 h-4 w-4 shrink-0 text-gray-400" />
				<a href="mailto:{equipment.email}" class="break-all text-blue-600 hover:underline">
					{equipment.email}
				</a>
			</li>
		{/if}
	</ul>
</div>
