<script lang="ts">
	import Card from "$lib/components/ui/card.svelte";
	import * as Table from "$lib/components/ui/table";
	import Button from "$lib/components/ui/button.svelte";
	import { UserCog, Plus } from "lucide-svelte";
	
	// Mock data - replace with API calls
	let meetings = $state([
		{
			id: "1",
			title: "Q4 Planning Meeting",
			participants: 12,
			duration: "45 min",
			date: new Date("2024-01-15"),
			status: "completed"
		},
		{
			id: "2",
			title: "Product Roadmap Review",
			participants: 8,
			duration: "60 min",
			date: new Date("2024-01-14"),
			status: "completed"
		},
		{
			id: "3",
			title: "Sprint Retrospective",
			participants: 15,
			duration: "30 min",
			date: new Date("2024-01-13"),
			status: "completed"
		},
		{
			id: "4",
			title: "Client Demo Session",
			participants: 5,
			duration: "90 min",
			date: new Date("2024-01-12"),
			status: "completed"
		},
		{
			id: "5",
			title: "Team Standup",
			participants: 20,
			duration: "15 min",
			date: new Date("2024-01-11"),
			status: "completed"
		},
		{
			id: "6",
			title: "Design Review",
			participants: 7,
			duration: "40 min",
			date: new Date("2024-01-10"),
			status: "completed"
		},
		{
			id: "7",
			title: "Marketing Strategy",
			participants: 10,
			duration: "75 min",
			date: new Date("2024-01-09"),
			status: "completed"
		},
		{
			id: "8",
			title: "Budget Planning",
			participants: 6,
			duration: "55 min",
			date: new Date("2024-01-08"),
			status: "completed"
		}
	]);
	
	function formatDate(date: Date) {
		return date.toLocaleDateString("en-US", {
			year: "numeric",
			month: "short",
			day: "numeric",
			hour: "2-digit",
			minute: "2-digit"
		});
	}
</script>

<div class="space-y-8">
	<div class="flex items-center justify-between">
		<div class="flex items-center gap-3">
			<h1 class="text-3xl font-bold">Open Requests</h1>
		</div>
		<Button>
			<Plus class="h-4 w-4 mr-2" />
			Create Request
		</Button>
	</div>
	
	<Card>
		<Table.Root>
			<Table.Header>
				<Table.Row>
					<Table.Head>Title</Table.Head>
					<Table.Head>Description</Table.Head>
					<Table.Head>Open Date</Table.Head>
					<Table.Head>Last Update</Table.Head>
					<Table.Head>Status</Table.Head>
					<Table.Head class="text-right">Actions</Table.Head>
				</Table.Row>
			</Table.Header>
			<Table.Body>
				{#each meetings as meeting}
					<Table.Row>
						<Table.Cell class="font-medium">{meeting.title}</Table.Cell>
						<Table.Cell>{meeting.participants}</Table.Cell>
						<Table.Cell>{meeting.duration}</Table.Cell>
						<Table.Cell>{formatDate(meeting.date)}</Table.Cell>
						<Table.Cell>
							<span class="inline-flex items-center px-2 py-1 rounded-full text-xs font-medium bg-green-100 text-green-800 dark:bg-green-900 dark:text-green-200">
								{meeting.status}
							</span>
						</Table.Cell>
						<Table.Cell class="text-right">
							<button class="text-primary hover:underline text-sm">View Details</button>
						</Table.Cell>
					</Table.Row>
				{/each}
			</Table.Body>
		</Table.Root>
	</Card>
</div>
