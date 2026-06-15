"use client";

import Image from "next/image";
import Link from "next/link";
import { usePathname } from "next/navigation";

const navItems = [
  { href: "/overview", label: "Overview" },
  { href: "/modules", label: "Modulos" },
  { href: "/areas", label: "Areas" },
  { href: "/students", label: "Alumnos" },
  { href: "/feedback", label: "Feedback" }
];

export function Sidebar() {
  const pathname = usePathname();

  return (
    <aside className="sidebar">
      <div className="brand-block">
        <div className="brand-logo-wrap">
          <div className="brand-logo-mark">
            <Image
              src="/latam-logo.png"
              alt="LATAM Airlines"
              width={134}
              height={40}
              className="brand-logo"
              priority
            />
          </div>
        </div>
        <div className="brand-title">Product Academy Metrics</div>
        <p className="brand-copy">
          Panorama ejecutivo de adopcion, aprendizaje y valor percibido sobre la experiencia formativa de producto.
        </p>
      </div>

      <div className="sidebar-status">
        <div className="status-card">
          <span className="status-label">Modo</span>
          <strong>Local mock</strong>
        </div>
        <div className="status-card">
          <span className="status-label">Foco</span>
          <strong>Adopcion y aprendizaje</strong>
        </div>
      </div>

      <nav className="nav-list" aria-label="Principal">
        {navItems.map((item) => {
          const isActive = pathname === item.href;
          return (
            <Link key={item.href} href={item.href} className={`nav-link ${isActive ? "active" : ""}`}>
              <span>{item.label}</span>
              <span>{isActive ? "•" : ""}</span>
            </Link>
          );
        })}
      </nav>

      <div className="sidebar-footnote">
        Diseñado para evolucionar hacia Google Classroom, Forms y BigQuery, manteniendo un arranque local controlado y presentable.
      </div>
    </aside>
  );
}
