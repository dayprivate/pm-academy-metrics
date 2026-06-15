import { ModuleMetric } from "@/lib/api";

export function OverviewTable({ modules }: { modules: ModuleMetric[] }) {
  return (
    <section className="panel">
      <div className="card-header">
        <div>
          <h2 className="card-title">Resumen por modulo</h2>
          <p className="card-subtitle">Snapshot ejecutivo para lectura semanal</p>
        </div>
      </div>
      <div className="card-body table-wrap">
        <table>
          <thead>
            <tr>
              <th>Modulo</th>
              <th>Contenidos</th>
              <th>Completitud</th>
              <th>Nota prom.</th>
              <th>Utilidad</th>
              <th>Tiempo prom.</th>
            </tr>
          </thead>
          <tbody>
            {modules.map((module) => (
              <tr key={module.module_id}>
                <td>{module.module_name}</td>
                <td>{module.content_count}</td>
                <td>{module.completion_rate.toFixed(1)}%</td>
                <td>{module.average_score.toFixed(1)}</td>
                <td>{module.average_utility_rating.toFixed(2)}</td>
                <td>{module.average_completion_days.toFixed(1)} dias</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </section>
  );
}

