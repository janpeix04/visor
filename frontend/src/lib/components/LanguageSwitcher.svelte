<script lang="ts">
	import { m } from '#lib/paraglide/messages.js';
	import { getLocale, setLocale } from '#lib/paraglide/runtime.js';

	const languages = [
		{ code: 'ca', label: 'Català' },
		{ code: 'es', label: 'Español' },
		{ code: 'en', label: 'English' }
	] as const;

	const current = getLocale();
</script>

<div
	class="flex items-center shrink-0 gap-0.5 rounded-lg border border-gray-200 bg-gray-50 p-0.5"
	role="group"
	aria-label={m.language()}
>
	{#each languages as { code, label } (code)}
		<button
			type="button"
			lang={code}
			title={label}
			aria-label={label}
			aria-pressed={current === code}
			class="cursor-pointer rounded-md px-2 py-1 text-[0.8rem] font-bold uppercase transition-colors focus-visible:ring-2 focus-visible:ring-orange-400 focus-visible:outline-none {current ===
			code
				? 'bg-white text-gray-900 shadow-sm ring-1 ring-gray-200'
				: 'text-gray-500 hover:text-gray-800'}"
			onclick={() => setLocale(code)}
		>
			{code}
		</button>
	{/each}
</div>
