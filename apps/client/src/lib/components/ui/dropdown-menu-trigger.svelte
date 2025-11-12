<script lang="ts">
	interface DropdownMenuTriggerProps {
		asChild?: boolean;
		children?: import("svelte").Snippet;
		onclick?: (e: MouseEvent) => void;
		type?: "button" | "submit" | "reset";
		disabled?: boolean;
		class?: string;
		[key: string]: any;
	}

	let { asChild = false, children, onclick, type = "button", disabled = false, class: className = "", ...restProps }: DropdownMenuTriggerProps = $props();
</script>

{#if asChild}
	{@render children()}
{:else}
	<button {type} {disabled} {onclick} class={className} {...restProps}>
		{#if children}
			{@render children()}
		{/if}
	</button>
{/if}

