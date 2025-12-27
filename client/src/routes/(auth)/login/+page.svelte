<script>
    import Button from "$lib/components/ui/button.svelte";

    let name = '';
    let email = '';
    let password = '';
    let loading = false;
    let error = '';
    let message = '';

    async function registerUser(event) {
        event.preventDefault();
        loading = true;
        error = '';
        message = '';

        try {
            if (password.length < 8) {
                throw new Error('Password must be at least 8 characters long');
            }
            const res = await fetch('http://localhost:8000/users/login', {
                method: 'POST',
                credentials: "include",
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ email: email, password: password })
            });

            const data = await res.json().catch(() => ({}));
            if (!res.ok) throw new Error(data?.error || data?.message || 'Login Failed');

            message = 'Logged in successfully. Redirecting to dashboard...';
            setTimeout(() => (window.location.href = '/dashboard'), 1200);
        } catch (err) {
            error = err.message || 'Something went wrong';
        } finally {
            loading = false;
        }
    }
</script>

<section class="min-h-screen flex items-center justify-center bg-gray-50 p-6">
    <div class="w-full max-w-md bg-white rounded-lg shadow-md p-8">
        <h1 class="text-2xl text-center font-semibold mb-6">Login</h1>

        <form on:submit={registerUser} class="flex flex-col gap-4">
            <label class="flex flex-col text-sm">
                <span class="mb-1 font-medium">Email</span>
                <input
                    bind:value={email}
                    type="email"
                    id="email"
                    name="email"
                    required
                    class="w-full px-3 py-2 border rounded-md focus:outline-none focus:ring-2 focus:ring-blue-400"
                />
            </label>

            <label class="flex flex-col text-sm">
                <span class="mb-1 font-medium">Password</span>
                <input
                    bind:value={password}
                    type="password"
                    id="password"
                    name="password"
                    required
                    class="w-full px-3 py-2 border rounded-md focus:outline-none focus:ring-2 focus:ring-blue-400"
                />
            </label>

            <div class="flex items-center justify-between text-sm">
                <a href="/register" class="text-blue-600 hover:underline">Don't have an account? Register.</a>
            </div>

            {#if error}
                <div class="text-sm text-red-700 bg-red-50 p-2 rounded">{error}</div>
            {/if}

            {#if message}
                <div class="text-sm text-green-700 bg-green-50 p-2 rounded" aria-live="polite">{message}</div>
            {/if}

            <Button type="submit" class="mt-2" disabled={loading}>
                {#if loading}
                Logging in...
                {:else}
                Log in
                {/if}
            </Button>
        </form>
    </div>
</section>