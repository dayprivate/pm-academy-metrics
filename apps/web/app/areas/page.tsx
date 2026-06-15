"use client";

import { useEffect, useState } from "react";

import { MetricCard } from "@/components/metric-card";
import { PageHeader } from "@/components/page-header";
import { ProgressBars } from "@/components/progress-bars";
import { AreaMetric, fetchAreas } from "@/lib/api";

export default function AreasPage() {
  const [areas, setAreas] = useState<AreaMetric[]>([]);

  useEffect(() => {
    fetchAreas().then(setAreas);
  }, []);

  const totalStudents = areas.reduce((sum, area) => sum + area.students, 0);

  return (
    <>
      <PageHeader
        title="Areas"
        description="Distribucion de alumnos por jornada o producto, junto con avance, aprendizaje y utilidad percibida por cada area."
        eyebrow="Business segmentation"
        badge="Vista por area"
      />

      <section className="split-metrics">
        <MetricCard label="Areas monitoreadas" value={areas.length} context="Catalogo inicial del MVP" accent="dark" />
        <MetricCard label="Total alumnos" value={totalStudents} context="Poblacion sintetica local" />
        <MetricCard label="Mayor concentracion" value={areas[0]?.area ?? "-"} context="Area con mas inscritos" accent="brand" />
      </section>

      <section className="section-grid">
        <div className="panel">
          <div className="card-header">
            <div>
              <h2 className="card-title">Participacion por area</h2>
              <p className="card-subtitle">Completitud total sobre contenidos liberados</p>
            </div>
          </div>
          <div className="card-body">
            <ProgressBars
              items={areas.map((area) => ({
                label: area.area,
                value: area.completion_rate,
                caption: `${area.students} alumnos | ${area.average_score.toFixed(1)} promedio`
              }))}
            />
          </div>
        </div>

        <div className="panel">
          <div className="card-header">
            <div>
              <h2 className="card-title">Detalle</h2>
              <p className="card-subtitle">Vista tabular para comparacion rapida</p>
            </div>
          </div>
          <div className="card-body table-wrap">
            <table>
              <thead>
                <tr>
                  <th>Area</th>
                  <th>Alumnos</th>
                  <th>Avance</th>
                  <th>Nota prom.</th>
                  <th>Utilidad</th>
                </tr>
              </thead>
              <tbody>
                {areas.map((area) => (
                  <tr key={area.area}>
                    <td>{area.area}</td>
                    <td>{area.students}</td>
                    <td>{area.completion_rate.toFixed(1)}%</td>
                    <td>{area.average_score.toFixed(1)}</td>
                    <td>{area.average_utility_rating.toFixed(2)}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      </section>
    </>
  );
}
