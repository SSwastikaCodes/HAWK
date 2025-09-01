/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./src/**/*.{js,jsx,ts,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        'primary-bg': '#0a0a0a',
        'secondary-bg': '#0f1419',
        'card-bg': '#1a1f2e',
        'accent-blue': '#00d4ff',
        'accent-green': '#00ff88',
        'accent-red': '#ff0040',
        'text-primary': '#ffffff',
        'text-secondary': '#b0b8c1',
        'text-muted': '#6b7280',
        'border-color': '#2d3748',
      },
      fontFamily: {
        'orbitron': ['Orbitron', 'monospace'],
        'inter': ['Inter', 'sans-serif'],
      },
      animation: {
        'radar-sweep': 'radarSweep 2s linear infinite',
        'glow-pulse': 'glowPulse 3s ease-in-out infinite',
        'typing': 'typing 3.5s steps(40, end)',
        'blink-caret': 'blink-caret 0.75s step-end infinite',
        'grid-move': 'gridMove 20s linear infinite',
        'particle-float': 'particleFloat 6s ease-in-out infinite',
        'status-pulse': 'statusPulse 2s ease-in-out infinite',
        'point-glow': 'pointGlow 2s ease-in-out infinite',
        'node-pulse': 'nodePulse 3s ease-in-out infinite',
        'data-flow': 'dataFlow 4s linear infinite',
      },
      keyframes: {
        radarSweep: {
          '0%': { transform: 'translate(-50%, -50%) rotate(0deg)', opacity: '1' },
          '100%': { transform: 'translate(-50%, -50%) rotate(360deg)', opacity: '0' },
        },
        glowPulse: {
          '0%, 100%': { transform: 'scale(1)', opacity: '0.3' },
          '50%': { transform: 'scale(1.1)', opacity: '0.5' },
        },
        typing: {
          'from': { width: '0' },
          'to': { width: '100%' },
        },
        'blink-caret': {
          'from, to': { 'border-color': 'transparent' },
          '50%': { 'border-color': '#00d4ff' },
        },
        gridMove: {
          '0%': { transform: 'translate(0, 0)' },
          '100%': { transform: 'translate(50px, 50px)' },
        },
        particleFloat: {
          '0%, 100%': { transform: 'translateY(0px) scale(1)', opacity: '0.8' },
          '50%': { transform: 'translateY(-20px) scale(1.2)', opacity: '1' },
        },
        statusPulse: {
          '0%, 100%': { opacity: '1' },
          '50%': { opacity: '0.5' },
        },
        pointGlow: {
          '0%, 100%': { transform: 'scale(1)', opacity: '0.7' },
          '50%': { transform: 'scale(1.3)', opacity: '1' },
        },
        nodePulse: {
          '0%, 100%': { transform: 'scale(1)', opacity: '0.8' },
          '50%': { transform: 'scale(1.2)', opacity: '1' },
        },
        dataFlow: {
          '0%': { opacity: '0', transform: 'scale(0)' },
          '20%': { opacity: '1', transform: 'scale(1)' },
          '80%': { opacity: '1', transform: 'scale(1)' },
          '100%': { opacity: '0', transform: 'scale(0)' },
        },
      },
      boxShadow: {
        'glow-blue': '0 0 20px rgba(0, 212, 255, 0.5)',
        'glow-green': '0 0 20px rgba(0, 255, 136, 0.5)',
        'glow-red': '0 0 20px rgba(255, 0, 64, 0.5)',
      },
    },
  },
  plugins: [],
}
