export default function PrivacyPage() {
  return (
    <main className="mx-auto max-w-3xl px-6 py-16">
      <h1 className="text-4xl font-semibold text-navy">Privacy policy</h1>
      <div className="mt-8 space-y-4 text-sm leading-7 text-navy/80">
        <p>Nixie Scout only sends WhatsApp recommendations to users who explicitly opt in.</p>
        <p>You can unsubscribe with STOP, pause with PAUSE, or request deletion at any time.</p>
        <p>We store event preferences, message logs and recommendation history to improve relevance and provide auditability.</p>
        <p>Nixie Scout respects source attribution, robots.txt and platform terms. No scraping behind login walls.</p>
      </div>
    </main>
  )
}
