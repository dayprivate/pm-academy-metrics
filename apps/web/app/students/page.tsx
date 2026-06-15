"use client";

import { useEffect, useMemo, useState } from "react";

import { MetricCard } from "@/components/metric-card";
import { PageHeader } from "@/components/page-header";
import { fetchAreas, fetchModules, fetchStudents, AreaMetric, ModuleMetric, StudentRow } from "@/lib/api";

export default function StudentsPage() {
  const [students, setStudents] = useState<StudentRow[]>([]);
  const [areas, setAreas] = useState<AreaMetric[]>([]);
  const [modules, setModules] = useState<ModuleMetric[]>([]);
  const [selectedArea, setSelectedArea] = useState("");
  const [selectedModule, setSelectedModule] = useState("");

  useEffect(() => {
    fetchAreas().then(setAreas);
    fetchModules().then(setModules);
  }, []);

  useEffect(() => {
    fetchStudents({ area: selectedArea || undefined, module_id: selectedModule || undefined }).then(setStudents);
  }, [selectedArea, selectedModule]);

  const moduleOptions = useMemo(
    () => modules.map((module) => ({ value: module.module_id, label: module.module_name })),
    [modules]
  );
  const activeStudents = students.filter((student) => student.completed_contents > 0).length;
  const averageScore = students.length
    ? students.reduce((sum, student) => sum + student.average_score, 0) / students.length
    : 0;

  return (
    <>
      <PageHeader
        title="Alumnos"
        description="Tabla de seguimiento individual con foco en contenidos completados, pendientes, promedio y ultima actividad."
        eyebrow="Learner tracking"
        badge="Vista individual"
      />

      <section className="split-metrics">
        <MetricCard label="Alumnos visibles" value={students.length} context="Resultado segun filtros activos" accent="dark" />
        <MetricCard label="Con actividad" value={activeStudents} context="Tienen al menos un contenido completado" />
        <MetricCard label="Promedio visible" value={averageScore.toFixed(1)} context="Promedio del subconjunto actual" accent="brand" />
      </section>

      <section className="panel">
        <div className="filters">
          <div className="field">
            <label htmlFor="area-filter">Area</label>
            <select id="area-filter" value={selectedArea} onChange={(event) => setSelectedArea(event.target.value)}>
              <option value="">Todas</option>
              {areas.map((area) => (
                <option key={area.area} value={area.area}>
                  {area.area}
                </option>
              ))}
            </select>
          </div>
          <div className="field">
            <label htmlFor="module-filter">Modulo</label>
            <select id="module-filter" value={selectedModule} onChange={(event) => setSelectedModule(event.target.value)}>
              <option value="">Todos</option>
              {moduleOptions.map((module) => (
                <option key={module.value} value={module.value}>
                  {module.label}
                </option>
              ))}
            </select>
          </div>
        </div>

        <div className="card-body table-wrap">
          <table>
            <thead>
              <tr>
                <th>Alumno</th>
                <th>Email</th>
                <th>Area</th>
                <th>Completados</th>
                <th>Pendientes</th>
                <th>Promedio</th>
                <th>Ultima actividad</th>
              </tr>
            </thead>
            <tbody>
              {students.map((student) => (
                <tr key={student.student_email}>
                  <td>{student.student_name}</td>
                  <td>{student.student_email}</td>
                  <td>{student.area}</td>
                  <td>{student.completed_contents}</td>
                  <td>{student.pending_contents}</td>
                  <td>{student.average_score.toFixed(1)}</td>
                  <td>{student.latest_activity ? new Date(student.latest_activity).toLocaleDateString("es-CL") : "Sin actividad"}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </section>
    </>
  );
}
