<script lang="ts">
	import { cn } from "$lib/utils";

	interface TableBodyProps {
		class?: string;
		children?: import("svelte").Snippet;
	}

	let { class: className = "", children }: TableBodyProps = $props();
</script>

<tbody class={cn("[&_tr:last-child]:border-0", className)}>
	{#if children}
		{@render children()}
	{/if}
</tbody>
