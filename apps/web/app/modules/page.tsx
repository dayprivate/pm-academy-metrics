"use client";

import { useEffect, useMemo, useState } from "react";

import { MetricCard } from "@/components/metric-card";
import { PageHeader } from "@/components/page-header";
import { fetchModules, ModuleMetric } from "@/lib/api";

export default function ModulesPage() {
  const [modules, setModules] = useState<ModuleMetric[]>([]);
  const [selectedModuleId, setSelectedModuleId] = useState("");

  useEffect(() => {
    fetchModules().then((payload) => {
      setModules(payload);
      const firstReleased = payload.find((module) => module.is_released) ?? payload[0];
      setSelectedModuleId(firstReleased?.module_id ?? "");
    });
  }, []);

  const releasedModules = useMemo(
    () => modules.filter((module) => module.is_released),
    [modules]
  );
  const selectedModule =
    modules.find((module) => module.module_id === selectedModuleId) ?? modules[0];
  const releasedContents = releasedModules.reduce((sum, module) => sum + module.content_count, 0);
  const averageCompletion = releasedModules.length
    ? releasedModules.reduce((sum, module) => sum + module.completion_rate, 0) / releasedModules.length
    : 0;

  return (
    <>
      <PageHeader
        title="Modulos"
        description="Seguimiento por modulo con una navegacion preparada para crecer a medida que se liberen nuevos bloques de contenido."
        eyebrow="Learning performance"
        badge="Vista por modulo"
      />

      <section className="split-metrics">
        <MetricCard label="Modulos activos" value={releasedModules.length} context="Liberados en el entorno local" accent="dark" />
        <MetricCard label="Contenidos activos" value={releasedContents} context="Suma de contenidos en evaluacion" />
        <MetricCard label="Completitud promedio" value={`${averageCompletion.toFixed(1)}%`} context="Promedio entre modulos" accent="brand" />
      </section>

      <section className="panel">
        <div className="module-tabs-wrap">
          <div className="module-tabs">
            {modules.map((module) => {
              const isActive = module.module_id === selectedModule?.module_id;
              return (
                <button
                  key={module.module_id}
                  type="button"
                  className={`module-tab ${isActive ? "active" : ""} ${module.is_released ? "released" : "upcoming"}`}
                  onClick={() => setSelectedModuleId(module.module_id)}
                >
                  <span>{module.module_name}</span>
                  <small>{module.status_label}</small>
                </button>
              );
            })}
          </div>
        </div>

        {selectedModule ? (
          <article className="module-stage">
            <div className="card-header">
              <div>
                <h2 className="card-title">{selectedModule.module_name}</h2>
                <p className="card-subtitle">
                  {selectedModule.content_count} contenidos | {selectedModule.feedback_count} feedbacks
                </p>
              </div>
              <span className="pill">
                {selectedModule.is_released
                  ? `${selectedModule.completion_rate.toFixed(1)}% completitud`
                  : "Proximamente"}
              </span>
            </div>
            <div className="card-body stack">
              <div className="split-metrics">
                <MetricCard
                  label="Promedio"
                  value={selectedModule.is_released ? selectedModule.average_score.toFixed(1) : "-"}
                  context={selectedModule.is_released ? "Escala 0 a 100" : "Disponible al liberarse"}
                />
                <MetricCard
                  label="Utilidad"
                  value={selectedModule.is_released ? selectedModule.average_utility_rating.toFixed(2) : "-"}
                  context={selectedModule.is_released ? "Rating 1 a 5" : "Disponible al liberarse"}
                />
                <MetricCard
                  label="Tiempo promedio"
                  value={selectedModule.is_released ? `${selectedModule.average_completion_days.toFixed(1)} dias` : "-"}
                  context={selectedModule.is_released ? "Desde release hasta envio" : "Disponible al liberarse"}
                />
              </div>
              <div className="table-wrap">
                <table>
                  <thead>
                    <tr>
                      <th>Contenido</th>
                      <th>Estado</th>
                      <th>Completitud</th>
                      <th>Nota prom.</th>
                      <th>Utilidad</th>
                      <th>Feedbacks</th>
                    </tr>
                  </thead>
                  <tbody>
                    {selectedModule.contents.map((content) => (
                      <tr key={content.content_id}>
                        <td>{content.content_name}</td>
                        <td>
                          <span className={`table-status ${content.is_released ? "released" : "upcoming"}`}>
                            {content.status_label}
                          </span>
                        </td>
                        <td>{content.is_released ? `${content.completion_rate.toFixed(1)}%` : "-"}</td>
                        <td>{content.is_released ? content.average_score.toFixed(1) : "-"}</td>
                        <td>{content.is_released ? content.average_utility_rating.toFixed(2) : "-"}</td>
                        <td>{content.is_released ? content.feedback_count : "-"}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>
          </article>
        ) : null}
      </section>
    </>
  );
}
