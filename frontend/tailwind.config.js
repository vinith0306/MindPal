/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        // Calm/Pastel Mental Health Palette
        primary: {
          50: '#f0f9ff',
          100: '#e0f2fe',
          500: '#0ea5e9', // Sky blue
          600: '#0284c7',
          900: '#0c4a6e',
        },
        calm: {
          green: '#dcfce7', // Soft green
          blue: '#e0f2fe',  // Soft blue
          lavender: '#f3e8ff', // Soft purple
          rose: '#ffe4e6',   // Soft red
        }
      },
      fontFamily: {
        sans: ['Inter', 'sans-serif'],
      }
    },
  },
  plugins: [],
}
