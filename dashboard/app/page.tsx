export default function HomePage() {
  return (
    <main className="min-h-screen p-8">
      <header className="mb-8 border-b border-zinc-800 pb-4">
        <h1 className="text-2xl font-semibold tracking-tight">
          JettStream Control Plane
        </h1>
        <p className="mt-1 text-sm text-zinc-400">
          Live audit feed, Blueprint drift graph, and Global/Agent Kill Switch
        </p>
      </header>

      <section className="grid gap-6 md:grid-cols-3">
        <div className="rounded-lg border border-zinc-800 bg-zinc-900/50 p-5">
          <h2 className="text-sm font-medium text-zinc-300">Kill Switch</h2>
          <p className="mt-2 text-xs text-zinc-500">
            TODO: Wire global &amp; per-agent kill switch controls.
          </p>
        </div>

        <div className="rounded-lg border border-zinc-800 bg-zinc-900/50 p-5">
          <h2 className="text-sm font-medium text-zinc-300">Blueprint Graph</h2>
          <p className="mt-2 text-xs text-zinc-500">
            TODO: Render tool-call blueprint graph &amp; drift alerts.
          </p>
        </div>

        <div className="rounded-lg border border-zinc-800 bg-zinc-900/50 p-5">
          <h2 className="text-sm font-medium text-zinc-300">Live Audit Feed</h2>
          <p className="mt-2 text-xs text-zinc-500">
            TODO: Subscribe to proxy SSE telemetry stream.
          </p>
        </div>
      </section>
    </main>
  );
}
