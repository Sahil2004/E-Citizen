<script lang="ts">
	import Card from "$lib/components/ui/card.svelte";
	import * as Table from "$lib/components/ui/table";
	import { TrendingUp, Users as UsersIcon } from "lucide-svelte";
	
	// Mock data - replace with API calls
	let totalMeetings = $state(127);
	let totalTeams = $state(8);
	
	let teams = $state([
		{ id: "1", name: "Engineering Team" },
		{ id: "2", name: "Product Team" },
		{ id: "3", name: "Design Team" },
		{ id: "4", name: "Marketing Team" },
		{ id: "5", name: "Sales Team" },
		{ id: "6", name: "Support Team" }
	]);
	
	let meetings = $state([
		{
			id: "1",
			title: "Q4 Planning Meeting",
			participants: 12,
			date: new Date("2024-01-15")
		},
		{
			id: "2",
			title: "Product Roadmap Review",
			participants: 8,
			date: new Date("2024-01-14")
		},
		{
			id: "3",
			title: "Sprint Retrospective",
			participants: 15,
			date: new Date("2024-01-13")
		},
		{
			id: "4",
			title: "Client Demo Session",
			participants: 5,
			date: new Date("2024-01-12")
		},
		{
			id: "5",
			title: "Team Standup",
			participants: 20,
			date: new Date("2024-01-11")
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
	<h1 class="text-3xl font-bold">Dashboard</h1>
	
	<!-- Charts Section -->
	<div class="grid grid-cols-1 md:grid-cols-2 gap-6">
		<Card class="p-6">
			<div class="flex items-center justify-between">
				<div>
					<p class="text-sm font-medium text-muted-foreground">Total Meetings</p>
					<p class="text-3xl font-bold mt-2">{totalMeetings}</p>
				</div>
				<div class="h-12 w-12 rounded-full bg-primary/10 flex items-center justify-center">
					<TrendingUp class="h-6 w-6 text-primary" />
				</div>
			</div>
		</Card>
		
		<Card class="p-6">
			<div class="flex items-center justify-between">
				<div>
					<p class="text-sm font-medium text-muted-foreground">Total Teams</p>
					<p class="text-3xl font-bold mt-2">{totalTeams}</p>
				</div>
				<div class="h-12 w-12 rounded-full bg-primary/10 flex items-center justify-center">
					<UsersIcon class="h-6 w-6 text-primary" />
				</div>
			</div>
		</Card>
	</div>
	
	<!-- Teams Section -->
	<div>
		<h2 class="text-xl font-semibold mb-4">Teams</h2>
		<div class="flex gap-4 overflow-x-auto pb-4">
			{#each teams as team}
				<Card class="p-6 min-w-[200px] shrink-0 hover:shadow-md transition-shadow">
					<h3 class="font-medium">{team.name}</h3>
				</Card>
			{/each}
		</div>
	</div>
	
	<!-- Meetings Table -->
	<div>
		<h2 class="text-xl font-semibold mb-4">Recent Meetings</h2>
		<Card>
			<Table.Root>
				<Table.Header>
					<Table.Row>
						<Table.Head>Meeting Title</Table.Head>
						<Table.Head>Total Participants</Table.Head>
						<Table.Head>Date of Meeting</Table.Head>
					</Table.Row>
				</Table.Header>
				<Table.Body>
					{#each meetings as meeting}
						<Table.Row>
							<Table.Cell class="font-medium">{meeting.title}</Table.Cell>
							<Table.Cell>{meeting.participants}</Table.Cell>
							<Table.Cell>{formatDate(meeting.date)}</Table.Cell>
						</Table.Row>
					{/each}
				</Table.Body>
			</Table.Root>
		</Card>
	</div>
</div>

