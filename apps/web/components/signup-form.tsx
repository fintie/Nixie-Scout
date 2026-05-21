'use client'

import { useState } from 'react'

const cities = ['Sydney', 'Melbourne', 'Brisbane', 'Perth', 'Adelaide', 'Canberra']
const isGithubPages = process.env.NEXT_PUBLIC_GITHUB_PAGES === 'true'

export function SignupForm() {
  const [status, setStatus] = useState<string | null>(null)
  const [loading, setLoading] = useState(false)

  async function handleSubmit(formData: FormData) {
    setLoading(true)
    setStatus(null)

    const payload = Object.fromEntries(formData.entries())

    if (isGithubPages) {
      setStatus('This GitHub Pages demo is static. Connect the API deployment to enable live signup and WhatsApp onboarding.')
      setLoading(false)
      return
    }

    try {
      const response = await fetch('/api/signup', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload),
      })

      const data = await response.json()
      if (!response.ok) throw new Error(data.detail || 'Signup failed')
      setStatus('Nixie is on it. Check WhatsApp soon for your welcome ping.')
    } catch (error) {
      setStatus(error instanceof Error ? error.message : 'Something went wrong')
    } finally {
      setLoading(false)
    }
  }

  return (
    <form action={handleSubmit} className="space-y-4 rounded-3xl bg-white p-6 shadow-soft">
      <div>
        <label className="mb-2 block text-sm font-medium">Phone number</label>
        <input name="phoneNumber" placeholder="+61 4xx xxx xxx" required />
      </div>
      <div>
        <label className="mb-2 block text-sm font-medium">City</label>
        <select name="city" defaultValue="Sydney" required>
          {cities.map((city) => (
            <option key={city} value={city}>{city}</option>
          ))}
        </select>
      </div>
      <div>
        <label className="mb-2 block text-sm font-medium">What are you into?</label>
        <textarea
          name="rawInterestText"
          rows={4}
          placeholder="Sydney AI startup events, Web3 security, education, founder networking, investor events"
          required
        />
      </div>
      <div>
        <label className="flex items-start gap-3 rounded-2xl bg-cream p-4 text-sm">
          <input name="whatsappOptIn" type="checkbox" value="true" className="mt-1 h-4 w-4" required />
          <span>I agree to receive personalised WhatsApp event recommendations from Nixie Scout and I can unsubscribe anytime.</span>
        </label>
      </div>
      <button disabled={loading} className="w-full rounded-2xl bg-orange px-5 py-3 font-semibold text-white hover:bg-orange/90 disabled:opacity-60">
        {loading ? 'Scouting…' : 'Let Nixie Scout for Me'}
      </button>
      {isGithubPages ? <p className="text-sm text-navy/60">Static demo mode on GitHub Pages. Live signup needs the API deployed separately.</p> : null}
      {status ? <p className="text-sm text-eucalyptus">{status}</p> : null}
    </form>
  )
}
