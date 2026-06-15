import "./globals.css";
import { ReactNode } from "react";

import { Sidebar } from "@/components/sidebar";

export const metadata = {
  title: "Product Academy Metrics",
  description: "Dashboard local-first para Product Academy Metrics"
};

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="es">
      <body className="app-body">
        <div className="app-shell">
          <Sidebar />
          <main className="content">{children}</main>
        </div>
      </body>
    </html>
  );
}
