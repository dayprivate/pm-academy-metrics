type PageHeaderProps = {
  title: string;
  description: string;
  eyebrow?: string;
  badge?: string;
};

export function PageHeader({ title, description, eyebrow, badge }: PageHeaderProps) {
  return (
    <header className="page-header">
      <div>
        {eyebrow ? <div className="page-eyebrow">{eyebrow}</div> : null}
        <h1 className="page-title">{title}</h1>
        <p className="page-copy">{description}</p>
      </div>
      {badge ? <div className="header-badge">{badge}</div> : null}
    </header>
  );
}
