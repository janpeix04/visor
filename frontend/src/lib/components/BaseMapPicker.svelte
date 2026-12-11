<script lang="ts">
	import { m } from '#lib/paraglide/messages.js';
	import { mapLayers, selectedMapLayer } from '#lib/stores/userPreferences.ts';
</script>

<div class="grid grid-cols-2 gap-2" role="radiogroup" aria-label={m.base_map()}>
	{#each mapLayers as layer (layer.id)}
		{@const active = $selectedMapLayer === layer.id}
		<button
			type="button"
			role="radio"
			aria-checked={active}
			class="group cursor-pointer rounded-xl border p-1 text-left text-sm transition-colors focus-visible:ring-2 focus-visible:ring-blue-500 focus-visible:outline-none {active
				? 'border-blue-600 ring-1 ring-blue-600'
				: 'border-gray-200 hover:border-gray-300'}"
			onclick={() => selectedMapLayer.set(layer.id)}
		>
			<img
				src={layer.image}
				alt=""
				class="aspect-3/2 w-full rounded-lg object-cover"
				draggable="false"
			/>
			<span
				class="block px-1 pt-1 pb-0.5 {active ? 'font-semibold text-blue-600' : 'text-gray-700'}"
			>
				{layer.label()}
			</span>
		</button>
	{/each}
</div>
