<script lang="ts">
	import { cn } from "$lib/utils";

	interface DropdownMenuProps {
		class?: string;
		children?: import("svelte").Snippet;
	}

	let { class: className = "", children }: DropdownMenuProps = $props();
</script>

<div class={cn("relative", className)}>
	{#if children}
		{@render children()}
	{/if}
</div>

