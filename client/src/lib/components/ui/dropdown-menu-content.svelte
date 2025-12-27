<script lang="ts">
	import { cn } from "$lib/utils";

	interface DropdownMenuContentProps {
		open?: boolean;
		class?: string;
		align?: "start" | "end" | "center";
		children?: import("svelte").Snippet;
	}

	let { open = $bindable(false), class: className = "", align = "start", children }: DropdownMenuContentProps = $props();

	let contentRef: HTMLDivElement;

	function handleClickOutside(event: MouseEvent) {
		if (contentRef && !contentRef.contains(event.target as Node)) {
			open = false;
		}
	}

	function handleClick(event: MouseEvent) {
		event.stopPropagation();
	}

	$effect(() => {
		if (open) {
			document.addEventListener("click", handleClickOutside);
			return () => {
				document.removeEventListener("click", handleClickOutside);
			};
		}
	});
</script>

{#if open}
	<div
		bind:this={contentRef}
		class={cn(
			"absolute z-50 min-w-[8rem] overflow-hidden rounded-md border bg-popover p-1 text-popover-foreground shadow-md",
			align === "end" ? "right-0" : align === "center" ? "left-1/2 -translate-x-1/2" : "left-0",
			"mt-1",
			className
		)}
		onclick={handleClick}
	>
		{#if children}
			{@render children()}
		{/if}
	</div>
{/if}

