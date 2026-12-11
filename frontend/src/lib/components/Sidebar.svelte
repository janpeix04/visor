<script lang="ts">
	import { m } from '#lib/paraglide/messages.js';
	import Icon from './Icon.svelte';
	import BaseMapPicker from './BaseMapPicker.svelte';
	import SeasonToggle from './SeasonToggle.svelte';
	import LayerTree from './LayerTree.svelte';
	import LanguageSwitcher from './LanguageSwitcher.svelte';

	let {
		open,
		title,
		subtitle,
		onclose
	}: { open: boolean; title: string; subtitle: string; onclose: () => void } = $props();
</script>

<aside
	class="fixed inset-y-0 left-0 z-1001 flex w-[min(340px,88vw)] flex-col overflow-hidden border-r border-gray-200 bg-white shadow-2xl transition-transform duration-200 ease-out will-change-transform md:w-82.5 {open
		? 'translate-x-0'
		: '-translate-x-full'}"
	aria-label={m.map_layers()}
	inert={!open}
>
	<div class="flex h-full w-full flex-col">
		<header class="border-b border-gray-200 px-4 pt-4 pb-3">
			<div class="flex items-start justify-between gap-2">
				<h1 class="min-w-0 flex-1 text-[1.65rem] leading-tight font-semibold text-gray-900">
					{title}
				</h1>
				<LanguageSwitcher />
				<button
					type="button"
					class="flex h-8 w-8 shrink-0 cursor-pointer items-center justify-center rounded text-gray-500 hover:bg-gray-100 focus-visible:ring-2 focus-visible:ring-blue-500 focus-visible:outline-none md:hidden"
					aria-label={m.close()}
					onclick={onclose}
				>
					<Icon name="close" />
				</button>
			</div>
			<p class="mt-1 text-sm text-gray-500">{subtitle}</p>
		</header>

		<div class="flex-1 overflow-y-auto px-4 pb-4">
			<h2 class="mt-4 mb-2 text-sm font-semibold text-gray-900">{m.base_map()}</h2>
			<BaseMapPicker />

			<h2 class="mt-5 mb-2 text-sm font-semibold text-gray-900">{m.season()}</h2>
			<SeasonToggle />

			<h2 class="mt-5 mb-2 text-sm font-semibold text-gray-900">{m.layers()}</h2>
			<div class="-mx-2">
				<LayerTree />
			</div>
		</div>
	</div>
</aside>
