export default function Header() {
  return (
    <header className="relative z-10 border-b border-white/10 px-6 py-4"
            style={{ background: 'rgba(15, 23, 42, 0.8)', backdropFilter: 'blur(20px)' }}>
      <div className="max-w-5xl mx-auto flex items-center justify-between">

        {/* Logo */}
        <div className="flex items-center gap-3">
          <div className="w-10 h-10 rounded-xl flex items-center justify-center glow-emerald"
               style={{ background: 'linear-gradient(135deg, #10b981, #059669)' }}>
            <span className="text-white text-xl">📄</span>
          </div>
          <div>
            <h1 className="text-xl font-bold text-white"
                style={{ fontFamily: 'Playfair Display, Times New Roman, serif' }}>
              ResumeAI
            </h1>
            <p className="text-xs text-gray-400"
               style={{ fontFamily: 'Playfair Display, Times New Roman, serif' }}>
              ATS Evaluation Platform
            </p>
          </div>
        </div>

        {/* Status Only */}
        <div className="flex items-center gap-3">
          {/* Live Status */}
          <div className="flex items-center gap-2 px-3 py-1.5 rounded-full"
               style={{ background: 'rgba(16, 185, 129, 0.1)', border: '1px solid rgba(16, 185, 129, 0.3)' }}>
            <div className="w-2 h-2 rounded-full bg-emerald-400 animate-pulse"></div>
            <span className="text-xs text-emerald-400"
                  style={{ fontFamily: 'Playfair Display, Times New Roman, serif' }}>
              AI Online
            </span>
          </div>
        </div>

      </div>
    </header>
  )
}