<script lang="ts">
	import { page } from "$app/stores";
	import { ChevronDown, LayoutDashboard, Users, UserCog, Settings, Calendar } from "lucide-svelte";
	import Button from "$lib/components/ui/button.svelte";
	import DropdownMenu from "$lib/components/ui/dropdown-menu.svelte";
	import DropdownMenuTrigger from "$lib/components/ui/dropdown-menu-trigger.svelte";
	import DropdownMenuContent from "$lib/components/ui/dropdown-menu-content.svelte";
	import DropdownMenuItem from "$lib/components/ui/dropdown-menu-item.svelte";
	import { cn } from "$lib/utils";
	import { onMount } from "svelte";
	
	let { children } = $props();
	
	// let organizations = $state([
	// 	{ id: "1", name: "Acme Corp" },
	// 	{ id: "2", name: "Tech Solutions Inc" },
	// 	{ id: "3", name: "Startup Labs" }
	// ]);
	
	// let currentOrganization = $state(organizations[0]);
	// let dropdownOpen = $state(false);
	
	// function setOrganization(org: typeof organizations[0]) {
	// 	currentOrganization = org;
	// 	dropdownOpen = false;
	// }
	
	let currentPath = $derived($page.url.pathname);
	
	const navItems = [
		{ path: "/dashboard", label: "Dashboard" },
		{ path: "/openrequests", label: "Open Requests/Complaints" },
		{ path: "/closedrequests", label: "Closed Requests/Complaints"},
	];

	onMount(async () => {
		try {
        const res = await fetch('http://localhost:8000/users', {
            method: 'GET',
			credentials: "include",
            headers: { 'Content-Type': 'application/json' },
        });

        const data = await res.json().catch(() => ({}));
        if (!res.ok) throw new Error(data?.error || data?.message || 'Registration failed');
		} catch (error) {
			window.location.href = "/login";
		}
	})
</script>

<div class="flex h-screen bg-background">
	<!-- Sidebar -->
	<aside class="w-64 border-r border-sidebar-border bg-sidebar flex flex-col">
		<div class="p-4 border-b border-sidebar-border">
			<h1 class="text-xl font-bold text-sidebar-foreground">ECitizen</h1>
		</div>
		
		<!-- Organization Dropdown
		<div class="p-4 border-b border-sidebar-border">
			<DropdownMenu>
				<DropdownMenuTrigger
					class={cn(
						"w-full flex items-center justify-between px-3 py-2 rounded-md text-sm font-medium transition-colors",
						"bg-sidebar-accent text-sidebar-accent-foreground hover:bg-sidebar-accent/80"
					)}
					onclick={(e) => {
						e.stopPropagation();
						dropdownOpen = !dropdownOpen;
					}}
				>
					<span class="truncate">{currentOrganization.name}</span>
					<ChevronDown class="h-4 w-4 ml-2 shrink-0" />
				</DropdownMenuTrigger>
				<DropdownMenuContent bind:open={dropdownOpen} class="w-full">
					{#each organizations as org}
						<DropdownMenuItem
							class={cn(
								"w-full text-left",
								org.id === currentOrganization.id
									? "bg-sidebar-accent text-sidebar-accent-foreground"
									: ""
							)}
							onclick={(e) => {
								e.stopPropagation();
								setOrganization(org);
							}}
						>
							{org.name}
						</DropdownMenuItem>
					{/each}
				</DropdownMenuContent>
			</DropdownMenu>
		</div> -->
		
		<!-- Navigation -->
		<nav class="flex-1 px-4 py-4 space-y-1">
			{#each navItems as item}
				<a
					href={item.path}
					class={cn(
						"flex items-center gap-3 px-3 py-2 rounded-md text-sm font-medium transition-colors",
						currentPath === item.path || (currentPath?.startsWith && currentPath.startsWith(item.path + "/"))
							? "bg-sidebar-primary text-sidebar-primary-foreground"
							: "text-sidebar-foreground hover:bg-sidebar-accent hover:text-sidebar-accent-foreground"
					)}
				>
					{item.label}
				</a>
			{/each}
		</nav>
		
		<!-- Settings at bottom -->
		<div class="p-4 border-t border-sidebar-border">
			<a
				href="/settings"
				class={cn(
					"flex items-center gap-3 px-3 py-2 rounded-md text-sm font-medium transition-colors",
					currentPath?.includes("/dashboard/settings")
						? "bg-sidebar-primary text-sidebar-primary-foreground"
						: "text-sidebar-foreground hover:bg-sidebar-accent hover:text-sidebar-accent-foreground"
				)}
			>
				<Settings class="h-5 w-5" />
				Settings
			</a>
		</div>
	</aside>
	
	<!-- Main Content -->
	<main class="flex-1 overflow-auto">
		<div class="container mx-auto p-8">
			{@render children()}
		</div>
	</main>
</div>

<style>
	:global(html, body) {
		height: 100%;
		margin: 0;
		padding: 0;
	}
</style>

