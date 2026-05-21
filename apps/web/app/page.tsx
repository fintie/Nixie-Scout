import Link from 'next/link'
import { SignupForm } from '../components/signup-form'

const highlights = [
  'Daily or weekly WhatsApp digests',
  'Australia-first event matching',
  'Natural language interests, not clunky filters',
]

export default function HomePage() {
  return (
    <main className="min-h-screen bg-gradient-to-b from-cream via-white to-cream">
      <section className="mx-auto grid max-w-7xl gap-12 px-6 py-16 lg:grid-cols-[1.1fr_0.9fr] lg:px-8">
        <div className="space-y-8">
          <div className="inline-flex items-center gap-2 rounded-full bg-orange/10 px-4 py-2 text-sm font-medium text-orange">
            🦊 Nixie Scout, built for Australian events
          </div>
          <div className="space-y-5">
            <h1 className="max-w-3xl text-5xl font-semibold tracking-tight text-navy sm:text-6xl">
              Nixie Scout, Your AI Event Fox for Australia
            </h1>
            <p className="max-w-2xl text-lg leading-8 text-navy/75">
              Tell Nixie what you’re into. She’ll ping you on WhatsApp when it’s happening.
            </p>
          </div>
          <div className="grid gap-3 sm:grid-cols-3">
            {highlights.map((item) => (
              <div key={item} className="rounded-2xl border border-navy/10 bg-white p-4 text-sm shadow-soft">
                {item}
              </div>
            ))}
          </div>
          <div className="rounded-3xl bg-navy p-6 text-cream shadow-soft">
            <p className="text-sm uppercase tracking-[0.2em] text-orange">How it works</p>
            <ol className="mt-4 space-y-3 text-sm leading-6 text-cream/90">
              <li>1. Drop your number, city and interests.</li>
              <li>2. Nixie gathers events from Luma, Eventbrite, Meetup, Humanitix, Ticketmaster, Bandsintown and more.</li>
              <li>3. You get concise WhatsApp picks with clear reasons why they match you.</li>
            </ol>
          </div>
          <div className="flex gap-4 text-sm text-navy/70">
            <Link href="/privacy" className="underline underline-offset-4">Privacy policy</Link>
            <Link href="/admin" className="underline underline-offset-4">Admin dashboard</Link>
          </div>
        </div>
        <div className="lg:pt-8">
          <SignupForm />
        </div>
      </section>
    </main>
  )
}
