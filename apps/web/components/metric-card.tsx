type MetricCardProps = {
  label: string;
  value: string | number;
  context: string;
  accent?: "default" | "brand" | "dark";
};

export function MetricCard({ label, value, context, accent = "default" }: MetricCardProps) {
  return (
    <article className={`panel metric-card metric-card-${accent}`}>
      <span className="metric-label">{label}</span>
      <span className="metric-value">{value}</span>
      <span className="metric-context">{context}</span>
    </article>
  );
}
