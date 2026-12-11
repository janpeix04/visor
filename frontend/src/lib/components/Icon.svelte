<script lang="ts">
	import { icons, type IconName } from '#lib/utils/icons.ts';

	let { name, class: className = 'h-5 w-5' }: { name: IconName; class?: string } = $props();
</script>

<svg
	xmlns="http://www.w3.org/2000/svg"
	viewBox="0 0 24 24"
	fill="none"
	stroke="currentColor"
	stroke-width="2"
	stroke-linecap="round"
	stroke-linejoin="round"
	class={className}
	aria-hidden="true"
>
	{@html icons[name]}
</svg>
