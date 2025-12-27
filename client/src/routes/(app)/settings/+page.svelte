<script lang="ts">
	import Card from "$lib/components/ui/card.svelte";
	import Button from "$lib/components/ui/button.svelte";
	import { Settings, User, Bell, Shield, Palette } from "lucide-svelte";
	import { onMount } from "svelte";
	
	let settings = $state({
		email: "user@example.com",
		name: "John Doe",
	});
	
	function updateNotification(type: "email" | "push" | "sms") {
		settings.notifications[type] = !settings.notifications[type];
	}
	
	function updateTheme(theme: "light" | "dark") {
		settings.theme = theme;
	}

	async function logout() {
		try {
			const res = await fetch('http://localhost:8000/users/logout', {
				method: 'POST',
				credentials: 'include',
				headers: { 'Content-Type': 'application/json' },
			});
			const data = await res.json().catch(() => ({}));
			if (!res.ok) throw new Error(data?.error || data?.message || 'Logout failed');
			window.location.href = "/login";
		} catch (error) {
			console.error('Logout failed:', error);
		}
	}

	onMount(async () => {
		try {
			const res = await fetch('http://localhost:8000/users', {
				method: 'GET',
				credentials: 'include',
				headers: { 'Content-Type': 'application/json' },
			});
			const data = await res.json().catch(() => ({}));
			if (!res.ok) throw new Error(data?.error || data?.message || 'Failed to fetch user data');
			settings.name = data.name;
			settings.email = data.email;
		} catch (error) {
			// window.location.href = "/login";
		}
	})
</script>

<div class="space-y-8">
	<div class="flex items-center gap-3">
		<Settings class="h-6 w-6" />
		<h1 class="text-3xl font-bold">Settings</h1>
	</div>
	
	<div class="grid gap-6">
		<!-- Profile Settings -->
		<Card class="p-6">
			<div class="flex items-center gap-3 mb-6">
				<User class="h-5 w-5" />
				<h2 class="text-xl font-semibold">Profile</h2>
			</div>
			<div class="space-y-4">
				<div>
					<label for="name" class="block text-sm font-medium mb-2">Name</label>
					<input
						id="name"
						type="text"
						bind:value={settings.name}
						readonly
						class="w-full px-3 py-2 border border-input rounded-md bg-background focus:outline-none focus:ring-2 focus:ring-ring"
					/>
				</div>
				<div>
					<label for="email" class="block text-sm font-medium mb-2">Email</label>
					<input
						id="email"
						type="email"
						bind:value={settings.email}
						readonly
						class="w-full px-3 py-2 border border-input rounded-md bg-background focus:outline-none focus:ring-2 focus:ring-ring"
					/>
				</div>
				<Button onclick={() => logout()}>Logout</Button>
			</div>
		</Card>
		
		<!-- Notifications
		<Card class="p-6">
			<div class="flex items-center gap-3 mb-6">
				<Bell class="h-5 w-5" />
				<h2 class="text-xl font-semibold">Notifications</h2>
			</div>
			<div class="space-y-4">
				<label class="flex items-center justify-between cursor-pointer">
					<div>
						<div class="font-medium">Email Notifications</div>
						<div class="text-sm text-muted-foreground">Receive updates via email</div>
					</div>
					<input
						type="checkbox"
						checked={settings.notifications.email}
						onchange={() => updateNotification("email")}
						class="h-4 w-4 rounded border-input"
					/>
				</label>
				<label class="flex items-center justify-between cursor-pointer">
					<div>
						<div class="font-medium">Push Notifications</div>
						<div class="text-sm text-muted-foreground">Receive browser push notifications</div>
					</div>
					<input
						type="checkbox"
						checked={settings.notifications.push}
						onchange={() => updateNotification("push")}
						class="h-4 w-4 rounded border-input"
					/>
				</label>
				<label class="flex items-center justify-between cursor-pointer">
					<div>
						<div class="font-medium">SMS Notifications</div>
						<div class="text-sm text-muted-foreground">Receive updates via SMS</div>
					</div>
					<input
						type="checkbox"
						checked={settings.notifications.sms}
						onchange={() => updateNotification("sms")}
						class="h-4 w-4 rounded border-input"
					/>
				</label>
			</div>
		</Card>
		
		<Card class="p-6">
			<div class="flex items-center gap-3 mb-6">
				<Palette class="h-5 w-5" />
				<h2 class="text-xl font-semibold">Appearance</h2>
			</div>
			<div class="space-y-4">
				<div>
					<label class="block text-sm font-medium mb-2">Theme</label>
					<div class="flex gap-2">
						<Button
							variant={settings.theme === "light" ? "default" : "outline"}
							onclick={() => updateTheme("light")}
						>
							Light
						</Button>
						<Button
							variant={settings.theme === "dark" ? "default" : "outline"}
							onclick={() => updateTheme("dark")}
						>
							Dark
						</Button>
					</div>
				</div>
			</div>
		</Card>
		
		<Card class="p-6">
			<div class="flex items-center gap-3 mb-6">
				<Shield class="h-5 w-5" />
				<h2 class="text-xl font-semibold">Security</h2>
			</div>
			<div class="space-y-4">
				<label class="flex items-center justify-between cursor-pointer">
					<div>
						<div class="font-medium">Two-Factor Authentication</div>
						<div class="text-sm text-muted-foreground">Add an extra layer of security</div>
					</div>
					<input
						type="checkbox"
						checked={settings.twoFactor}
						onchange={() => settings.twoFactor = !settings.twoFactor}
						class="h-4 w-4 rounded border-input"
					/>
				</label>
				<div>
					<Button variant="outline">Change Password</Button>
				</div>
			</div>
		</Card> -->
	</div>
</div>

