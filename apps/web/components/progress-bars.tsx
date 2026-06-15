type ProgressItem = {
  label: string;
  value: number;
  caption: string;
};

export function ProgressBars({ items }: { items: ProgressItem[] }) {
  return (
    <div className="bar-list">
      {items.map((item) => (
        <div key={item.label} className="bar-row">
          <div className="bar-head">
            <strong className="bar-label">{item.label}</strong>
            <span>{item.value.toFixed(1)}%</span>
          </div>
          <div className="bar-track">
            <div className="bar-fill" style={{ width: `${Math.min(item.value, 100)}%` }} />
          </div>
          <div className="metric-context">{item.caption}</div>
        </div>
      ))}
    </div>
  );
}
