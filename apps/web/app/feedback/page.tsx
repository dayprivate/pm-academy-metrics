"use client";

import { useEffect, useState } from "react";

import { MetricCard } from "@/components/metric-card";
import { PageHeader } from "@/components/page-header";
import { AreaMetric, FeedbackItem, ModuleMetric, fetchAreas, fetchFeedback, fetchModules } from "@/lib/api";

export default function FeedbackPage() {
  const [feedback, setFeedback] = useState<FeedbackItem[]>([]);
  const [areas, setAreas] = useState<AreaMetric[]>([]);
  const [modules, setModules] = useState<ModuleMetric[]>([]);
  const [selectedArea, setSelectedArea] = useState("");
  const [selectedModule, setSelectedModule] = useState("");
  const [selectedRating, setSelectedRating] = useState("");

  useEffect(() => {
    fetchAreas().then(setAreas);
    fetchModules().then(setModules);
  }, []);

  useEffect(() => {
    fetchFeedback({
      area: selectedArea || undefined,
      module_id: selectedModule || undefined,
      rating: selectedRating || undefined
    }).then(setFeedback);
  }, [selectedArea, selectedModule, selectedRating]);

  const highSignal = feedback.filter((item) => item.utility_rating >= 4).length;

  return (
    <>
      <PageHeader
        title="Feedback"
        description="Lectura cualitativa de comentarios por modulo, contenido, area y rating de utilidad."
        eyebrow="Voice of learner"
        badge="Feedback cualitativo"
      />

      <section className="split-metrics">
        <MetricCard label="Comentarios visibles" value={feedback.length} context="Listado segun filtros activos" accent="dark" />
        <MetricCard label="Alta utilidad" value={highSignal} context="Rating 4 o 5 dentro de la seleccion" />
        <MetricCard label="Cobertura actual" value={selectedArea || selectedModule || selectedRating ? "Filtrada" : "Total"} context="Lectura ajustable por modulo, area y rating" accent="brand" />
      </section>

      <section className="panel">
        <div className="filters">
          <div className="field">
            <label htmlFor="feedback-area">Area</label>
            <select id="feedback-area" value={selectedArea} onChange={(event) => setSelectedArea(event.target.value)}>
              <option value="">Todas</option>
              {areas.map((area) => (
                <option key={area.area} value={area.area}>
                  {area.area}
                </option>
              ))}
            </select>
          </div>
          <div className="field">
            <label htmlFor="feedback-module">Modulo</label>
            <select id="feedback-module" value={selectedModule} onChange={(event) => setSelectedModule(event.target.value)}>
              <option value="">Todos</option>
              {modules.map((module) => (
                <option key={module.module_id} value={module.module_id}>
                  {module.module_name}
                </option>
              ))}
            </select>
          </div>
          <div className="field">
            <label htmlFor="feedback-rating">Rating</label>
            <select id="feedback-rating" value={selectedRating} onChange={(event) => setSelectedRating(event.target.value)}>
              <option value="">Todos</option>
              {[5, 4, 3, 2, 1].map((rating) => (
                <option key={rating} value={String(rating)}>
                  {rating}
                </option>
              ))}
            </select>
          </div>
        </div>

        <div className="feedback-grid">
          {feedback.map((item) => (
            <article key={item.response_id} className="feedback-card">
              <div className="feedback-meta">
                <span className="pill">Utilidad {item.utility_rating}/5</span>
                <span>{new Date(item.submitted_at).toLocaleDateString("es-CL")}</span>
              </div>
              <div>
                <strong>{item.content_name}</strong>
                <div className="card-subtitle">
                  {item.module_name} | {item.area}
                </div>
              </div>
              <p className="feedback-text">{item.feedback_text}</p>
            </article>
          ))}
        </div>
      </section>
    </>
  );
}
