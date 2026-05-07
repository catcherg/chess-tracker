import { apiUrl } from "@/lib/utils";

export default function Home() {
  return (
    <main className="flex min-h-screen items-center justify-center p-8">
      <div className="max-w-xl text-center">
        <p className="mb-2 text-sm font-medium uppercase tracking-widest text-gray-500">
          Phase 1
        </p>
        <h1 className="mb-4 text-4xl font-bold">Chess Tracker</h1>
        <p className="mb-6 text-lg text-gray-600">
          Scaffold is alive. Backend should be reachable at{" "}
          <code className="rounded bg-gray-100 px-2 py-1 text-sm">{apiUrl}</code>.
        </p>
        <p className="text-sm text-gray-500">
          Next: Phase 2 — database models &amp; migrations.
        </p>
      </div>
    </main>
  );
}
