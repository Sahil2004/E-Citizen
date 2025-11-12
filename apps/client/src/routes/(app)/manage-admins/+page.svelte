<script lang="ts">
	import Card from "$lib/components/ui/card.svelte";
	import * as Table from "$lib/components/ui/table";
	import Button from "$lib/components/ui/button.svelte";
	import { UserCog, Plus } from "lucide-svelte";
	
	// Mock data - replace with API calls
	let admins = $state([
		{
			id: "1",
			name: "John Doe",
			email: "john.doe@example.com",
			role: "Owner",
			addedDate: new Date("2024-01-01")
		},
		{
			id: "2",
			name: "Jane Smith",
			email: "jane.smith@example.com",
			role: "Admin",
			addedDate: new Date("2024-01-05")
		},
		{
			id: "3",
			name: "Bob Johnson",
			email: "bob.johnson@example.com",
			role: "Admin",
			addedDate: new Date("2024-01-10")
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
			<UserCog class="h-6 w-6" />
			<h1 class="text-3xl font-bold">Manage Admins</h1>
		</div>
		<Button>
			<Plus class="h-4 w-4 mr-2" />
			Add Admin
		</Button>
	</div>
	
	<Card>
		<Table.Root>
			<Table.Header>
				<Table.Row>
					<Table.Head>Name</Table.Head>
					<Table.Head>Email</Table.Head>
					<Table.Head>Role</Table.Head>
					<Table.Head>Added Date</Table.Head>
					<Table.Head class="text-right">Actions</Table.Head>
				</Table.Row>
			</Table.Header>
			<Table.Body>
				{#each admins as admin}
					<Table.Row>
						<Table.Cell class="font-medium">{admin.name}</Table.Cell>
						<Table.Cell>{admin.email}</Table.Cell>
						<Table.Cell>
							<span class="inline-flex items-center px-2 py-1 rounded-full text-xs font-medium bg-primary/10 text-primary">
								{admin.role}
							</span>
						</Table.Cell>
						<Table.Cell>{formatDate(admin.addedDate)}</Table.Cell>
						<Table.Cell class="text-right">
							<Button variant="ghost" size="sm">Remove</Button>
						</Table.Cell>
					</Table.Row>
				{/each}
			</Table.Body>
		</Table.Root>
	</Card>
</div>

