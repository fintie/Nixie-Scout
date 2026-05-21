import type { Config } from 'tailwindcss'

const config: Config = {
  content: [
    './app/**/*.{js,ts,jsx,tsx}',
    './components/**/*.{js,ts,jsx,tsx}',
  ],
  theme: {
    extend: {
      colors: {
        cream: '#FFF7EB',
        orange: '#F97316',
        navy: '#102A43',
        eucalyptus: '#2F855A',
      },
      boxShadow: {
        soft: '0 20px 60px rgba(16,42,67,0.12)',
      }
    },
  },
  plugins: [],
}

export default config
