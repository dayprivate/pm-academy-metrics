"use client";

import { useEffect, useState } from "react";

import { MetricCard } from "@/components/metric-card";
import { OverviewHeatmap } from "@/components/overview-heatmap";
import { PageHeader } from "@/components/page-header";
import { ProgressBars } from "@/components/progress-bars";
import { OverviewTable } from "@/components/overview-table";
import { fetchHeatmap, fetchOverview, fetchModules, HeatmapMetrics, OverviewMetrics, ModuleMetric } from "@/lib/api";

export default function OverviewPage() {
  const [overview, setOverview] = useState<OverviewMetrics | null>(null);
  const [modules, setModules] = useState<ModuleMetric[]>([]);
  const [heatmap, setHeatmap] = useState<HeatmapMetrics | null>(null);
  const [error, setError] = useState<string | null>(null);
  const releasedModules = modules.filter((module) => module.is_released);

  useEffect(() => {
    Promise.all([fetchOverview(), fetchModules(), fetchHeatmap()])
      .then(([overviewPayload, modulePayload, heatmapPayload]) => {
        setOverview(overviewPayload);
        setModules(modulePayload);
        setHeatmap(heatmapPayload);
      })
      .catch(() => setError("No se pudo cargar la informacion local del dashboard."));
  }, []);

  if (error) {
    return <div className="panel empty-state">{error}</div>;
  }

  if (!overview || !heatmap) {
    return <div className="panel empty-state">Cargando metricas del MVP local...</div>;
  }

  return (
    <>
      <PageHeader
        title="Overview"
        description="Vista ejecutiva de adopcion, avance, aprendizaje y utilidad percibida sobre los modulos liberados de Product Academy."
        eyebrow="Executive learning dashboard"
        badge="MVP local-first"
      />

      <section className="hero-panel">
        <div className="hero-copy">
          <span className="hero-kicker">Product Academy performance pulse</span>
          <h2 className="hero-title">Una lectura ejecutiva para seguir traccion, progreso y valor aplicado por contenido.</h2>
          <p className="hero-text">
            El dashboard ya consolida una capa analitica local con señal de adopcion, desempeno y feedback cualitativo lista para evolucionar hacia integraciones reales.
          </p>
        </div>
        <div className="hero-stats">
          <div className="hero-stat">
            <span className="hero-stat-label">Estado actual</span>
            <strong>{overview.released_modules} modulos liberados</strong>
          </div>
          <div className="hero-stat">
            <span className="hero-stat-label">Cobertura</span>
            <strong>{overview.total_students} personas inscritas</strong>
          </div>
          <div className="hero-stat">
            <span className="hero-stat-label">Señal clave</span>
            <strong>{overview.average_utility_rating.toFixed(2)} de utilidad percibida</strong>
          </div>
        </div>
      </section>

      <section className="metrics-grid">
        <MetricCard label="Total inscritos" value={overview.total_students} context="Dataset sintetico local" accent="dark" />
        <MetricCard label="Modulos liberados" value={overview.released_modules} context="Modulos 0, 1, 2 y 3" />
        <MetricCard label="Contenidos liberados" value={overview.released_contents} context="Solo contenidos activos" />
        <MetricCard label="Avance general" value={`${overview.overall_progress_percent}%`} context={`${overview.pending_submissions} envios pendientes`} accent="brand" />
        <MetricCard label="Promedio general" value={overview.average_score.toFixed(1)} context="Escala 0 a 100" />
        <MetricCard label="Utilidad percibida" value={overview.average_utility_rating.toFixed(2)} context="Rating promedio 1 a 5" />
        <MetricCard label="Feedbacks" value={overview.feedback_count} context="Comentarios no vacios" />
        <MetricCard label="Modo de datos" value="Mock" context="Capa reemplazable por BigQuery" />
      </section>

      <section className="section-grid">
        <div className="panel">
          <div className="card-header">
            <div>
              <h2 className="card-title">Progreso por modulo</h2>
              <p className="card-subtitle">Comparativo rapido de completitud y rendimiento</p>
            </div>
          </div>
          <div className="card-body">
            <ProgressBars
              items={releasedModules.map((module) => ({
                label: module.module_name,
                value: module.completion_rate,
                caption: `${module.average_score.toFixed(1)} promedio | ${module.average_utility_rating.toFixed(2)} utilidad`
              }))}
            />
          </div>
        </div>

        <div className="panel">
          <div className="card-header">
            <div>
              <h2 className="card-title">Lectura rapida</h2>
              <p className="card-subtitle">Lo que este MVP ya permite monitorear</p>
            </div>
          </div>
          <div className="card-body stack">
            <div className="insight-card">
              <span className="metric-label">Adopcion</span>
              <span className="metric-value">{releasedModules[0]?.completion_rate.toFixed(1)}%</span>
              <span className="metric-context">El onboarding arranca con mayor traccion.</span>
            </div>
            <div className="insight-card">
              <span className="metric-label">Aprendizaje</span>
              <span className="metric-value">{overview.average_score.toFixed(1)}</span>
              <span className="metric-context">Promedio consolidado sobre cuestionarios respondidos.</span>
            </div>
            <div className="insight-card">
              <span className="metric-label">Voz del alumno</span>
              <span className="metric-value">{overview.feedback_count}</span>
              <span className="metric-context">Feedback cualitativo listo para filtrar por area y contenido.</span>
            </div>
          </div>
        </div>
      </section>

      <OverviewTable modules={releasedModules} />
      <OverviewHeatmap heatmap={heatmap} />
    </>
  );
}
