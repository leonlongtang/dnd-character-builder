import tailwindcss from "@tailwindcss/vite";
import react from "@vitejs/plugin-react";
import { defineConfig } from "vite";

const api = { target: "http://localhost:8000", changeOrigin: true };
// /campaigns and /characters are also SPA routes: a page load (Accept: text/html) gets the app, not the API.
const apiOrPage = {
  ...api,
  bypass: (req: { headers: { accept?: string } }) => (req.headers.accept?.includes("text/html") ? "/index.html" : undefined),
};

export default defineConfig({
  plugins: [react(), tailwindcss()],
  server: {
    port: 5173,
    proxy: {
      "/dnd": api,
      "/users": api,
      "/campaigns": apiOrPage,
      "/characters": apiOrPage,
      "/health": api,
    },
  },
});
