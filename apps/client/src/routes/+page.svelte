<script>
  import { onMount } from "svelte";

  let file;
  let transcript = "";
  let actionPoints = [];
  let email = "";
  let loading = false;

  // Mock API calls (replace with your backend endpoints)
  async function uploadRecording() {
    if (!file) return alert("Please upload a recording first!");
    loading = true;

    // Simulate backend processing
    await new Promise((res) => setTimeout(res, 2000));

    // Mocked results
    transcript = "This is the AI-generated transcript of your meeting.";
    actionPoints = [
      "Follow up with client about budget",
      "Prepare slides for Monday’s meeting",
      "Send project updates by Friday"
    ];

    loading = false;
  }

  async function sendEmail() {
    if (!email) return alert("Please enter an email!");
    loading = true;

    // Simulate email sending
    await new Promise((res) => setTimeout(res, 1500));

    alert(`Transcript & action points sent to ${email}`);
    loading = false;
  }
</script>

<style>
  header {
    display: flex;
    justify-content: space-between;
    padding: 1.2rem 2rem;
    background: #0f172a;
    color: white;
  }
  nav ul {
    display: flex;
    gap: 1rem;
    list-style: none;
  }
  nav a {
    text-decoration: none;
    color: white;
    font-weight: 500;
  }
  main {
    max-width: 800px;
    margin: 2rem auto;
    padding: 2rem;
    text-align: center;
  }
  .upload {
    margin: 2rem 0;
    padding: 1.5rem;
    border: 2px dashed #475569;
    border-radius: 8px;
    background: #f8fafc;
  }
  button {
    background: #2563eb;
    color: white;
    padding: 0.8rem 1.5rem;
    margin-top: 1rem;
    border: none;
    border-radius: 6px;
    cursor: pointer;
  }
  button:disabled {
    background: #94a3b8;
    cursor: not-allowed;
  }
  .results {
    margin-top: 2rem;
    text-align: left;
    background: #f1f5f9;
    padding: 1.5rem;
    border-radius: 8px;
  }
  .email-box {
    margin-top: 2rem;
    display: flex;
    gap: 1rem;
  }
  input {
    flex: 1;
    padding: 0.7rem;
    border-radius: 6px;
    border: 1px solid #cbd5e1;
  }
</style>

<header>
  <h1>HeyElix</h1>
  <!-- <nav>
    <ul>
      <li><a href="#features">Features</a></li>
      <li><a href="#demo">Demo</a></li>
      <li><a href="#contact">Contact</a></li>
    </ul>
  </nav> -->
</header>

<main>
  <section>
    <h2>AI Assistant for Smarter Meetings</h2>
    <p>Upload a meeting recording and get transcripts, action points, and email follow-ups instantly.</p>
  </section>

  <section id="demo" class="upload">
    <h3>Upload Meeting Recording</h3>
    <input type="file" accept="audio/*,video/*" on:change={(e) => file = e.target.files[0]} />
    <button on:click={uploadRecording} disabled={loading}>
      {loading ? "Processing..." : "Generate Transcript & Actions"}
    </button>
  </section>

  {#if transcript}
    <section class="results">
      <h3>Transcript</h3>
      <p>{transcript}</p>
      <h3>Action Points</h3>
      <ul>
        {#each actionPoints as point}
          <li>{point}</li>
        {/each}
      </ul>
    </section>

    <section class="email-box">
      <input type="email" placeholder="Enter email to send results" bind:value={email} />
      <button on:click={sendEmail} disabled={loading}>
        {loading ? "Sending..." : "Send Email"}
      </button>
    </section>
  {/if}
</main>