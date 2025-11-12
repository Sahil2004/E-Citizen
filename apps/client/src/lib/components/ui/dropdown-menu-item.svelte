<script lang="ts">
	import { cn } from "$lib/utils";

	interface DropdownMenuItemProps {
		class?: string;
		children?: import("svelte").Snippet;
		type?: "button" | "submit" | "reset";
		disabled?: boolean;
		onclick?: (e: MouseEvent) => void;
		[key: string]: any;
	}

	let { class: className = "", children, type = "button", disabled = false, onclick, ...restProps }: DropdownMenuItemProps = $props();
</script>

<button
	{type}
	{disabled}
	{onclick}
	class={cn(
		"relative flex cursor-default select-none items-center rounded-sm px-2 py-1.5 text-sm outline-none transition-colors hover:bg-accent hover:text-accent-foreground focus:bg-accent focus:text-accent-foreground data-[disabled]:pointer-events-none data-[disabled]:opacity-50",
		className
	)}
	{...restProps}
>
	{#if children}
		{@render children()}
	{/if}
</button>

