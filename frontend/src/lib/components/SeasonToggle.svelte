<script lang="ts">
	import { m } from '#lib/paraglide/messages.js';
	import { selectableSeasons, selectedSeason } from '#lib/stores/userPreferences.ts';

	const labels = { winter: () => m.winter(), summer: () => m.summer() };
</script>

<div
	role="radiogroup"
	aria-label={m.season()}
	class="grid grid-cols-2 gap-1 rounded-lg bg-gray-100 p-1"
>
	{#each selectableSeasons as season (season)}
		{@const active = $selectedSeason === season}
		<button
			type="button"
			role="radio"
			aria-checked={active}
			class="cursor-pointer rounded-md px-3 py-1.5 text-sm font-medium focus-visible:ring-2 focus-visible:ring-blue-500 focus-visible:outline-none {active
				? 'bg-white text-gray-900 shadow-sm'
				: 'text-gray-600 hover:text-gray-900'}"
			onclick={() => ($selectedSeason = season)}
		>
			{labels[season]()}
		</button>
	{/each}
</div>
