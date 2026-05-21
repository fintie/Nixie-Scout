const cards = [
  { title: 'Users', value: '128', note: 'Opt-ins, status, city and frequency' },
  { title: 'Events', value: '642', note: 'Fresh, deduped and enriched listings' },
  { title: 'Recommendations', value: '1,924', note: 'User-event matches and reasons' },
  { title: 'Message logs', value: '3,114', note: 'WhatsApp inbound and outbound history' },
]

const sections = [
  'Users',
  'Events',
  'Sources',
  'Recommendations',
  'Message logs',
  'Manual event import',
  'Featured events',
  'Sponsor campaigns',
]

export default function AdminPage() {
  return (
    <main className="min-h-screen bg-slate-50 px-6 py-10">
      <div className="mx-auto max-w-7xl space-y-8">
        <div>
          <p className="text-sm font-medium text-orange">Admin dashboard</p>
          <h1 className="mt-2 text-4xl font-semibold text-navy">Nixie Scout operations cockpit</h1>
        </div>
        <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-4">
          {cards.map((card) => (
            <div key={card.title} className="rounded-3xl bg-white p-5 shadow-soft">
              <p className="text-sm text-navy/60">{card.title}</p>
              <p className="mt-3 text-3xl font-semibold text-navy">{card.value}</p>
              <p className="mt-2 text-sm text-navy/70">{card.note}</p>
            </div>
          ))}
        </div>
        <div className="grid gap-4 lg:grid-cols-[260px_1fr]">
          <aside className="rounded-3xl bg-white p-5 shadow-soft">
            <ul className="space-y-3 text-sm text-navy/80">
              {sections.map((section) => <li key={section}>{section}</li>)}
            </ul>
          </aside>
          <section className="rounded-3xl bg-white p-6 shadow-soft">
            <h2 className="text-xl font-semibold text-navy">Admin actions</h2>
            <div className="mt-4 grid gap-3 md:grid-cols-2">
              {['Approve/reject event', 'Edit category', 'Trigger recommendation run', 'Inspect match score', 'Send test WhatsApp message', 'View source health'].map((action) => (
                <div key={action} className="rounded-2xl border border-navy/10 p-4 text-sm text-navy/80">{action}</div>
              ))}
            </div>
          </section>
        </div>
      </div>
    </main>
  )
}
