import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "JettStream Control Plane",
  description: "Agentic Guardrail Proxy — Live Audit Feed, Blueprints & Kill Switch",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body className="bg-zinc-950 text-zinc-100 antialiased">{children}</body>
    </html>
  );
}
