import { useState } from 'react'
import Header from './components/Header'
import UploadPanel from './components/UploadPanel'
import ResultsDashboard from './components/ResultsDashboard'
import { useAnalysis } from './hooks/useAnalysis'

export default function App() {
  const [file, setFile] = useState(null)
  const [jobDescription, setJobDescription] = useState('')
  const { status, data, error, progress, analyze } = useAnalysis()

  const handleAnalyze = () => {
    analyze(file, jobDescription)
  }

  return (
    <div className="min-h-screen bg-[#0f172a] relative overflow-hidden">

      {/* Animated Background Orbs */}
      <div className="orb orb-1"></div>
      <div className="orb orb-2"></div>
      <div className="orb orb-3"></div>

      {/* Grid Pattern */}
      <div className="grid-pattern"></div>

      {/* Content */}
      <div className="relative z-10">
        <Header />

        <main className="max-w-5xl mx-auto px-4 py-8 space-y-6">

          {/* Hero Text */}
          <div className="text-center py-8 fade-in-up">
            <h2 className="text-4xl font-bold text-white mb-3"
                style={{ fontFamily: 'Playfair Display, Times New Roman, serif' }}>
              AI-Powered Resume Evaluator
            </h2>
            <p className="text-gray-400 text-lg"
               style={{ fontFamily: 'Playfair Display, Times New Roman, serif' }}>
              Upload your resume and get instant ATS score with AI analysis
            </p>
          </div>

          <UploadPanel
            file={file}
            jobDescription={jobDescription}
            onFileChange={setFile}
            onJDChange={setJobDescription}
          />

          {error && (
            <div className="p-4 rounded-xl bg-red-500/10 border border-red-500/30 text-red-400 text-sm fade-in-up">
              ❌ {error}
            </div>
          )}

          {/* Analyze Button */}
          <button
            onClick={handleAnalyze}
            disabled={status === 'loading'}
            className="w-full py-4 rounded-xl text-white text-base font-semibold
                       transition-all duration-300 flex items-center justify-center gap-3
                       disabled:opacity-50 disabled:cursor-not-allowed glow-emerald"
            style={{
              background: status === 'loading'
                ? 'rgba(16, 185, 129, 0.5)'
                : 'linear-gradient(135deg, #10b981, #059669)',
              fontFamily: 'Playfair Display, Times New Roman, serif'
            }}
          >
            {status === 'loading' ? (
              <div className="w-full">
                <div className="flex items-center justify-center gap-3 mb-2">
                  <div className="w-5 h-5 border-2 border-white/30 border-t-white rounded-full animate-spin" />
                  <span>Analyzing with AI... {progress}%</span>
                </div>
                <div className="w-full bg-white/20 rounded-full h-1.5 mx-auto max-w-xs">
                  <div
                    className="h-1.5 rounded-full bg-white transition-all duration-300"
                    style={{ width: `${progress}%` }}
                  />
                </div>
              </div>
            ) : (
              'Analyze Resume with AI'
            )}
          </button>

          {status === 'success' && data && (
            <div className="fade-in-up">
              <ResultsDashboard data={data} />
            </div>
          )}

        </main>

        {/* Footer — SAHI JAGAH HAI AB */}
        <footer className="text-center py-8 mt-6">
          <p style={{
            fontFamily: 'Playfair Display, Times New Roman, serif',
            color: 'rgba(255,255,255,0.4)',
            fontSize: '14px'
          }}>
            Developed by{' '}
            <span style={{ color: '#10b981', fontWeight: '600' }}>
              Muskan Nadeem
            </span>
          </p>
        </footer>

      </div>
    </div>
  )
}