<script lang="ts">
	import Card from "$lib/components/ui/card.svelte";
	import * as Table from "$lib/components/ui/table";
	import Button from "$lib/components/ui/button.svelte";
	import { Users, Plus } from "lucide-svelte";
	
	// Mock data - replace with API calls
	let teams = $state([
		{
			id: "1",
			name: "Engineering Team",
			members: 12,
			owner: "John Doe",
			createdDate: new Date("2024-01-01")
		},
		{
			id: "2",
			name: "Product Team",
			members: 8,
			owner: "Jane Smith",
			createdDate: new Date("2024-01-05")
		},
		{
			id: "3",
			name: "Design Team",
			members: 6,
			owner: "Bob Johnson",
			createdDate: new Date("2024-01-10")
		},
		{
			id: "4",
			name: "Marketing Team",
			members: 10,
			owner: "Alice Williams",
			createdDate: new Date("2024-01-15")
		}
	]);
	
	function formatDate(date: Date) {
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
			<Users class="h-6 w-6" />
			<h1 class="text-3xl font-bold">Manage Teams</h1>
		</div>
		<Button>
			<Plus class="h-4 w-4 mr-2" />
			Create Team
		</Button>
	</div>
	
	<Card>
		<Table.Root>
			<Table.Header>
				<Table.Row>
					<Table.Head>Team Name</Table.Head>
					<Table.Head>Members</Table.Head>
					<Table.Head>Owner</Table.Head>
					<Table.Head>Created Date</Table.Head>
					<Table.Head class="text-right">Actions</Table.Head>
				</Table.Row>
			</Table.Header>
			<Table.Body>
				{#each teams as team}
					<Table.Row>
						<Table.Cell class="font-medium">{team.name}</Table.Cell>
						<Table.Cell>{team.members}</Table.Cell>
						<Table.Cell>{team.owner}</Table.Cell>
						<Table.Cell>{formatDate(team.createdDate)}</Table.Cell>
						<Table.Cell class="text-right">
							<div class="flex justify-end gap-2">
								<Button variant="ghost" size="sm">Edit</Button>
								<Button variant="ghost" size="sm">Delete</Button>
							</div>
						</Table.Cell>
					</Table.Row>
				{/each}
			</Table.Body>
		</Table.Root>
	</Card>
</div>

