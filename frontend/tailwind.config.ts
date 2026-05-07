import type { Config } from "tailwindcss";

const config: Config = {
  content: ["./src/**/*.{ts,tsx}"],
  theme: {
    extend: {
      // Phase 8 will add rank tier colors (bronze, silver, gold, ...) here.
    },
  },
  plugins: [],
};

export default config;
