import type { Config } from 'tailwindcss';

export default {
  darkMode: 'class',
  content: ['./index.html', './src/**/*.{ts,tsx}'],
  theme: {
    extend: {
      fontFamily: { sans: ['Inter', 'ui-sans-serif', 'system-ui'] },
      colors: {
        ink: '#0f172a',
        mist: '#f8fafc',
        accent: '#2563eb',
        coral: '#f97316',
        emerald: '#10b981'
      },
      boxShadow: { soft: '0 12px 40px -24px rgba(15, 23, 42, 0.35)' }
    }
  },
  plugins: []
} satisfies Config;
