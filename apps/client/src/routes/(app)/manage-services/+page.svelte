<script lang="ts">
	import Card from "$lib/components/ui/card.svelte";
	import * as Table from "$lib/components/ui/table";
	import Button from "$lib/components/ui/button.svelte";
	import { Settings, Plus, CheckCircle2, XCircle } from "lucide-svelte";
	
	// Mock data - replace with API calls
	let services = $state([
		{
			id: "1",
			name: "Google Calendar",
			type: "Calendar Integration",
			status: "connected",
			connectedDate: new Date("2024-01-01")
		},
		{
			id: "2",
			name: "Zoom",
			type: "Video Conferencing",
			status: "connected",
			connectedDate: new Date("2024-01-05")
		},
		{
			id: "3",
			name: "Microsoft Teams",
			type: "Video Conferencing",
			status: "disconnected",
			connectedDate: null
		},
		{
			id: "4",
			name: "Slack",
			type: "Communication",
			status: "disconnected",
			connectedDate: null
		}
	]);
	
	function formatDate(date: Date | null) {
		if (!date) return "Not connected";
		return date.toLocaleDateString("en-US", {
			year: "numeric",
			month: "short",
			day: "numeric"
		});
	}
</script>

<div class="space-y-8">
	<div class="flex items-center justify-between">
		<div class="flex items-center gap-3">
			<Settings class="h-6 w-6" />
			<h1 class="text-3xl font-bold">Manage Services</h1>
		</div>
		<Button>
			<Plus class="h-4 w-4 mr-2" />
			Add Service
		</Button>
	</div>
	
	<Card>
		<Table.Root>
			<Table.Header>
				<Table.Row>
					<Table.Head>Service Name</Table.Head>
					<Table.Head>Type</Table.Head>
					<Table.Head>Status</Table.Head>
					<Table.Head>Connected Date</Table.Head>
					<Table.Head class="text-right">Actions</Table.Head>
				</Table.Row>
			</Table.Header>
			<Table.Body>
				{#each services as service}
					<Table.Row>
						<Table.Cell class="font-medium">{service.name}</Table.Cell>
						<Table.Cell>{service.type}</Table.Cell>
						<Table.Cell>
							{#if service.status === "connected"}
								<span class="inline-flex items-center gap-1 px-2 py-1 rounded-full text-xs font-medium bg-green-100 text-green-800 dark:bg-green-900 dark:text-green-200">
									<CheckCircle2 class="h-3 w-3" />
									Connected
								</span>
							{:else}
								<span class="inline-flex items-center gap-1 px-2 py-1 rounded-full text-xs font-medium bg-gray-100 text-gray-800 dark:bg-gray-900 dark:text-gray-200">
									<XCircle class="h-3 w-3" />
									Disconnected
								</span>
							{/if}
						</Table.Cell>
						<Table.Cell>{formatDate(service.connectedDate)}</Table.Cell>
						<Table.Cell class="text-right">
							{#if service.status === "connected"}
								<Button variant="ghost" size="sm">Disconnect</Button>
							{:else}
								<Button size="sm">Connect</Button>
							{/if}
						</Table.Cell>
					</Table.Row>
				{/each}
			</Table.Body>
		</Table.Root>
	</Card>
</div>

