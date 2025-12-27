<script lang="ts">
  let open = $state(false);
</script>

<nav class="bg-white/60 backdrop-blur sticky top-0 z-20">
  <div class="max-w-6xl mx-auto px-6 py-4 flex items-center justify-between">
    <a href="/" class="flex items-center gap-3">
      <div class="w-10 h-10 flex items-center justify-center rounded-md bg-blue-600 text-white font-bold">E</div>
      <div class="text-lg font-semibold">ECitizen</div>
    </a>

    <div class="hidden sm:flex items-center gap-6 text-sm">
      <a href="/dashboard" class="text-slate-700 hover:text-blue-600">Dashboard</a>
      <a href="/login" class="text-slate-700 hover:text-blue-600">Login</a>
      <a href="/register" class="rounded-md px-3 py-2 bg-blue-600 text-white hover:bg-blue-700">New Citizen</a>
    </div>

    <button class="sm:hidden p-2 rounded-md" on:click={()=> open = !open} aria-label="toggle menu">
      <svg class="w-6 h-6 text-slate-700" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="{open ? 'M6 18L18 6M6 6l12 12' : 'M4 6h16M4 12h16M4 18h16'}"/>
      </svg>
    </button>
  </div>

  {#if open}
    <div class="sm:hidden bg-white/80 px-6 pb-6">
      <a href="/dashboard" class="block py-2 text-slate-700">Dashboard</a>
      <a href="/login" class="block py-2 text-slate-700">Login</a>
      <a href="/register" class="block py-2 rounded-md px-3 py-2 bg-blue-600 text-white text-center mt-2">New Citizen</a>
    </div>
  {/if}
</nav>

<header class="min-h-[60vh] flex items-center">
  <div class="max-w-6xl mx-auto px-6 flex flex-col-reverse md:flex-row items-center gap-10 py-16">
    <div class="w-full md:w-1/2">
      <h1 class="text-4xl sm:text-5xl font-extrabold text-slate-900 leading-tight">
        ECitizen — A simpler way to request and track services
      </h1>
      <p class="mt-4 text-slate-600 max-w-xl">
        Post requests, lodge complaints, and follow up with departments — all in one transparent portal designed for citizens.
      </p>

      <div class="mt-6 flex flex-col sm:flex-row gap-3">
        <a href="/register" class="inline-flex items-center justify-center px-5 py-3 bg-blue-600 text-white rounded-md shadow hover:bg-blue-700">
          Get started
        </a>
        <a href="#features" class="inline-flex items-center justify-center px-5 py-3 border rounded-md text-slate-700 hover:bg-slate-50">
          Learn more
        </a>
      </div>

      <ul class="mt-6 grid grid-cols-2 gap-3 text-sm text-slate-600 max-w-md">
        <li><strong class="text-slate-800">Secure:</strong> Role-based access and protected sessions.</li>
        <li><strong class="text-slate-800">Transparent:</strong> Status updates and department responses.</li>
        <li><strong class="text-slate-800">Accessible:</strong> Mobile-friendly and easy to use.</li>
        <li><strong class="text-slate-800">Community:</strong> View public requests and collaborate.</li>
      </ul>
    </div>

    <div class="w-full md:w-1/2 flex justify-center">
      <div class="w-full max-w-md bg-gradient-to-tr from-white to-blue-50 border rounded-2xl p-6 shadow-lg">
        <div class="mb-4">
          <div class="text-xs text-slate-500">Recent public request</div>
          <div class="mt-2 text-sm font-medium text-slate-900">Streetlight not working in Sector 5</div>
        </div>

        <div class="bg-white rounded-lg p-4 border">
          <div class="flex justify-between items-start">
            <div>
              <div class="text-xs text-slate-500">Department</div>
              <div class="text-sm font-semibold">Public Works</div>
            </div>
            <div class="text-xs text-amber-600 font-semibold">Open</div>
          </div>

          <p class="mt-3 text-sm text-slate-600">Residents reported a streetlight outage affecting safety at night. Requested inspection and repair.</p>

          <div class="mt-4 flex items-center justify-between text-xs text-slate-500">
            <div>2 comments</div>
            <div>3 days ago</div>
          </div>
        </div>
      </div>
    </div>
  </div>
</header>

<section id="features" class="py-12 bg-slate-50">
  <div class="max-w-6xl mx-auto px-6">
    <h2 class="text-2xl font-semibold text-slate-900">What you can do</h2>
    <p class="mt-2 text-slate-600 max-w-2xl">Create requests, track status, and engage with departments. Simple workflows built for citizens.</p>

    <div class="mt-6 grid gap-6 sm:grid-cols-3">
      <div class="bg-white p-5 rounded-lg shadow-sm border">
        <div class="text-blue-600 mb-3">
          <svg class="w-8 h-8" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 7v10a2 2 0 002 2h14a2 2 0 002-2V7M16 3v4M8 3v4"/></svg>
        </div>
        <h3 class="font-semibold">Post requests</h3>
        <p class="mt-2 text-sm text-slate-600">Submit service needs or complaints with attachments and location details.</p>
      </div>

      <div class="bg-white p-5 rounded-lg shadow-sm border">
        <div class="text-blue-600 mb-3">
          <svg class="w-8 h-8" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 10h4l3 8 4-16 3 8h4"/></svg>
        </div>
        <h3 class="font-semibold">Track progress</h3>
        <p class="mt-2 text-sm text-slate-600">Follow status updates from departments and receive notifications.</p>
      </div>

      <div class="bg-white p-5 rounded-lg shadow-sm border">
        <div class="text-blue-600 mb-3">
          <svg class="w-8 h-8" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 8h10M7 12h4m1 8a9 9 0 100-18 9 9 0 000 18z"/></svg>
        </div>
        <h3 class="font-semibold">Engage & collaborate</h3>
        <p class="mt-2 text-sm text-slate-600">Comment, support, or escalate requests to improve outcomes.</p>
      </div>
    </div>
  </div>
</section>

<footer class="py-8">
  <div class="max-w-6xl mx-auto px-6 flex flex-col sm:flex-row justify-between items-center text-sm text-slate-500">
    <div>© {new Date().getFullYear()} ECitizen</div>
    <div class="mt-3 sm:mt-0 flex gap-4">
      <a href="#" class="hover:underline">Privacy</a>
      <a href="#" class="hover:underline">Terms</a>
      <a href="/login" class="text-blue-600 hover:underline">Admin</a>
    </div>
  </div>
</footer>