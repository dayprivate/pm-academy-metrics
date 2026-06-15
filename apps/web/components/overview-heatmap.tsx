import { HeatmapMetrics } from "@/lib/api";

function getHeatClass(value: number) {
  if (value >= 85) return "heat-pill high";
  if (value >= 60) return "heat-pill medium";
  if (value > 0) return "heat-pill low";
  return "heat-pill empty";
}

export function OverviewHeatmap({ heatmap }: { heatmap: HeatmapMetrics }) {
  return (
    <section className="panel">
      <div className="card-header">
        <div>
          <h2 className="card-title">Heatmap de desempeño por jornada y contenido</h2>
          <p className="card-subtitle">
            Lectura transversal de avance por area sobre los contenidos actualmente liberados.
          </p>
        </div>
      </div>
      <div className="card-body heatmap-scroll">
        <table className="heatmap-table">
          <thead>
            <tr>
              <th>Jornada</th>
              <th>Participantes</th>
              {heatmap.contents.map((content) => (
                <th key={content.content_id}>{content.content_name}</th>
              ))}
            </tr>
          </thead>
          <tbody>
            {heatmap.rows.map((row) => (
              <tr key={row.area}>
                <td className="heatmap-area">{row.area}</td>
                <td>{row.participants}</td>
                {row.cells.map((cell) => (
                  <td key={`${row.area}-${cell.content_id}`}>
                    {cell.participants > 0 ? (
                      <span className={getHeatClass(cell.completion_percent)}>
                        {Math.round(cell.completion_percent)}%
                      </span>
                    ) : (
                      <span className="heat-dash">—</span>
                    )}
                  </td>
                ))}
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </section>
  );
}
