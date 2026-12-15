<script lang="ts">
	import { m } from '#lib/paraglide/messages.js';
	import Icon from './Icon.svelte';
	import { icons } from '#lib/utils/icons.ts';
	import { layerDefinitions, seasonGroups } from '#lib/utils/layers.ts';
	import {
		selectedSeason,
		layerPreference,
		layerPreferences,
		setLayerHiddenCategories,
		setLayerVisible,
		toggleLayerCategory
	} from '#lib/stores/userPreferences.ts';

	let collapsed = $state<Record<string, boolean>>({});
</script>

{#each seasonGroups.filter((g) => g.id === 'all-year' || g.id === $selectedSeason) as group (group.id)}
	{@const groupLayers = layerDefinitions.filter((l) => l.season === group.id)}
	{#if groupLayers.length > 0}
		<h3
			class="mt-3 mb-1 px-2 text-xs font-semibold tracking-wide text-gray-500 uppercase first:mt-0"
		>
			{group.label()}
		</h3>
		<ul>
			{#each groupLayers as layer (layer.id)}
				{@const pref = layerPreference($layerPreferences, layer.id)}
				{@const hidden = new Set(pref.hiddenCategories)}
				{@const isOpen = !collapsed[layer.id]}
				<li>
					<div class="flex items-center gap-1 rounded-lg px-1 py-1 hover:bg-gray-50">
						<button
							type="button"
							class="flex h-8 w-8 shrink-0 cursor-pointer items-center justify-center rounded text-gray-500 hover:bg-gray-100 focus-visible:ring-2 focus-visible:ring-blue-500 focus-visible:outline-none"
							aria-label={isOpen ? m.hide_symbology() : m.show_symbology()}
							aria-expanded={isOpen}
							onclick={() => (collapsed[layer.id] = isOpen)}
						>
							<Icon
								name="chevron"
								class="h-4 w-4 transition-transform {isOpen ? '' : '-rotate-90'}"
							/>
						</button>
						<label class="flex flex-1 cursor-pointer items-center gap-2 py-1">
							<input
								type="checkbox"
								class="h-4 w-4 rounded border-gray-300 text-blue-600 focus:ring-blue-500"
								checked={pref.visible}
								onchange={() => setLayerVisible(layer.id, !pref.visible)}
							/>
							<Icon name={layer.icon} class="h-4 w-4 text-gray-600" />
							<span class="text-sm font-semibold text-gray-900">{layer.label()}</span>
						</label>
					</div>

					{#if isOpen}
						<div class="mb-1 ml-9 {pref.visible ? '' : 'opacity-50'}">
							<div class="flex gap-3 px-2 pt-1 text-xs">
								<button
									type="button"
									class="cursor-pointer text-blue-600 hover:underline disabled:cursor-default disabled:text-gray-400 disabled:no-underline"
									disabled={!pref.visible}
									onclick={() => setLayerHiddenCategories(layer.id, [])}
								>
									{m.select_all()}
								</button>
								<button
									type="button"
									class="cursor-pointer text-blue-600 hover:underline disabled:cursor-default disabled:text-gray-400 disabled:no-underline"
									disabled={!pref.visible}
									onclick={() =>
										setLayerHiddenCategories(
											layer.id,
											layer.categories.map((c) => c.id)
										)}
								>
									{m.clear()}
								</button>
							</div>
							<ul>
								{#each layer.categories as category (category.id)}
									<li>
										<label
											class="flex items-center gap-2 rounded-lg px-2 py-1 hover:bg-gray-50 {pref.visible
												? 'cursor-pointer'
												: 'pointer-events-none'}"
										>
											<input
												type="checkbox"
												class="h-4 w-4 rounded border-gray-300 text-blue-600 focus:ring-blue-500"
												checked={!hidden.has(category.id)}
												disabled={!pref.visible}
												onchange={() => toggleLayerCategory(layer.id, category.id)}
											/>
											{#if !category.icon}
												<span
													class="flex h-6 w-6 shrink-0 items-center justify-center"
													aria-hidden="true"
												>
													<span
														class="h-1 w-5 rounded-full"
														style="background-color: {category.color}"
													></span>
												</span>
											{:else}
												<span
													class="flex h-6 w-6 shrink-0 items-center justify-center rounded-full"
													style="background-color: {category.color}"
												>
													<svg
														xmlns="http://www.w3.org/2000/svg"
														viewBox="0 0 24 24"
														fill="none"
														stroke="white"
														stroke-width="2"
														stroke-linecap="round"
														stroke-linejoin="round"
														class="h-3.5 w-3.5"
														aria-hidden="true"
													>
														{@html icons[category.icon]}
													</svg>
												</span>
											{/if}
											<span class="text-sm text-gray-800">{category.label()}</span>
										</label>
									</li>
								{/each}
							</ul>
						</div>
					{/if}
				</li>
			{/each}
		</ul>
	{/if}
{/each}
