import ScoreRing from './ScoreRing';

export default function ResultsDashboard({ data }) {
  const sections = [
    { name: 'Contact',    score: data.section_scores?.contact    ?? 0 },
    { name: 'Summary',   score: data.section_scores?.summary    ?? 0 },
    { name: 'Experience',score: data.section_scores?.experience ?? 0 },
    { name: 'Education', score: data.section_scores?.education  ?? 0 },
    { name: 'Skills',    score: data.section_scores?.skills     ?? 0 },
  ];

  const barColor = (score) =>
    score >= 80 ? '#10b981' : score >= 60 ? '#3b82f6' : '#f59e0b';

  return (
    <div className="space-y-6">

      {/* Top Row */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">

        {/* ATS Score */}
        <div className="bg-white dark:bg-gray-800 rounded-2xl border border-gray-100 dark:border-gray-700 p-6">
          <h3 className="text-sm font-medium text-gray-500 dark:text-gray-400 mb-2">
            🎯 ATS Score
          </h3>
          <ScoreRing score={data.ats_score} />
        </div>

        {/* Section Scores */}
        <div className="bg-white dark:bg-gray-800 rounded-2xl border border-gray-100 dark:border-gray-700 p-6">
          <h3 className="text-sm font-medium text-gray-500 dark:text-gray-400 mb-4">
            📋 Section Scores
          </h3>
          <div className="space-y-3">
            {sections.map(({ name, score }) => (
              <div key={name} className="flex items-center gap-3">
                <span className="text-xs text-gray-500 w-20 shrink-0">{name}</span>
                <div className="flex-1 h-2 bg-gray-100 dark:bg-gray-700 rounded-full overflow-hidden">
                  <div
                    className="h-full rounded-full transition-all duration-700"
                    style={{ width: `${score}%`, backgroundColor: barColor(score) }}
                  />
                </div>
                <span className="text-xs font-medium text-gray-700 dark:text-gray-300 w-8 text-right">
                  {score}%
                </span>
              </div>
            ))}
          </div>
        </div>
      </div>

      {/* Metrics Row */}
      <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
        {[
          { label: 'Keyword Match', value: `${data.keyword_analysis?.match_percentage ?? 0}%`, color: '#10b981' },
          { label: 'Skills Match',  value: `${data.skills_analysis?.match_percentage ?? 0}%`,  color: '#3b82f6' },
          { label: 'Missing Keywords', value: data.keyword_analysis?.missing?.length ?? 0,     color: '#ef4444' },
          { label: 'Semantic Score', value: data.semantic_similarity ?? 0,                      color: '#8b5cf6' },
        ].map(({ label, value, color }) => (
          <div key={label} className="bg-white dark:bg-gray-800 rounded-2xl border border-gray-100 dark:border-gray-700 p-4 text-center">
            <div className="text-2xl font-bold" style={{ color }}>{value}</div>
            <div className="text-xs text-gray-400 mt-1">{label}</div>
          </div>
        ))}
      </div>

      {/* Keywords */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">

        {/* Matched */}
        <div className="bg-white dark:bg-gray-800 rounded-2xl border border-gray-100 dark:border-gray-700 p-6">
          <h3 className="text-sm font-medium text-gray-500 dark:text-gray-400 mb-4">
            ✅ Matched Keywords
          </h3>
          <div className="flex flex-wrap gap-2">
            {data.keyword_analysis?.matched?.map(kw => (
              <span key={kw} className="px-3 py-1 rounded-full text-xs
                bg-emerald-50 dark:bg-emerald-900/30
                text-emerald-700 dark:text-emerald-400
                border border-emerald-200 dark:border-emerald-700">
                ✓ {kw}
              </span>
            ))}
          </div>
        </div>

        {/* Missing */}
        <div className="bg-white dark:bg-gray-800 rounded-2xl border border-gray-100 dark:border-gray-700 p-6">
          <h3 className="text-sm font-medium text-gray-500 dark:text-gray-400 mb-4">
            ❌ Missing Keywords
          </h3>
          <div className="flex flex-wrap gap-2">
            {data.keyword_analysis?.missing?.map(kw => (
              <span key={kw} className="px-3 py-1 rounded-full text-xs
                bg-red-50 dark:bg-red-900/30
                text-red-600 dark:text-red-400
                border border-red-200 dark:border-red-700">
                ✗ {kw}
              </span>
            ))}
          </div>
        </div>
      </div>

      {/* Suggestions */}
      <div className="bg-white dark:bg-gray-800 rounded-2xl border border-gray-100 dark:border-gray-700 p-6">
        <h3 className="text-sm font-medium text-gray-500 dark:text-gray-400 mb-4">
          💡 Improvement Suggestions
        </h3>
        <div className="space-y-3">
          {data.suggestions?.map((s, i) => (
            <div key={i} className={`p-3 rounded-xl text-sm border-l-4
              ${s.priority === 'high'
                ? 'border-red-400 bg-red-50 dark:bg-red-900/20 text-red-700 dark:text-red-400'
                : s.priority === 'medium'
                ? 'border-yellow-400 bg-yellow-50 dark:bg-yellow-900/20 text-yellow-700 dark:text-yellow-400'
                : 'border-emerald-400 bg-emerald-50 dark:bg-emerald-900/20 text-emerald-700 dark:text-emerald-400'
              }`}>
              <strong>{s.priority?.toUpperCase()}:</strong> {s.message}
            </div>
          ))}
        </div>
      </div>

    </div>
  );
}