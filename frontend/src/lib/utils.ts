/**
 * Base URL of the FastAPI backend.
 *
 * In dev: defaults to http://localhost:8000.
 * In prod (Vercel): set NEXT_PUBLIC_API_URL to your Droplet's public URL.
 */
export const apiUrl: string =
  process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";
