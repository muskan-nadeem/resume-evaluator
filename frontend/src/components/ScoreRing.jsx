import { useEffect, useRef } from 'react';

export default function ScoreRing({ score = 0 }) {
  const circleRef = useRef(null);
  const radius = 54;
  const circumference = 2 * Math.PI * radius;

  const color = score >= 80 ? '#10b981'
              : score >= 60 ? '#3b82f6'
              : score >= 40 ? '#f59e0b'
              : '#ef4444';

  const grade = score >= 80 ? 'Excellent ✨'
              : score >= 60 ? 'Good Match 👍'
              : score >= 40 ? 'Needs Work ⚠️'
              : 'Poor Match ❌';

  useEffect(() => {
    if (!circleRef.current) return;
    const offset = circumference - (score / 100) * circumference;
    circleRef.current.style.transition = 'stroke-dashoffset 1.2s ease-in-out';
    circleRef.current.style.strokeDashoffset = offset;
  }, [score, circumference]);

  return (
    <div className="flex flex-col items-center py-4">
      <svg width="160" height="160" viewBox="0 0 120 120">
        <circle cx="60" cy="60" r={radius}
          fill="none" stroke="#e5e7eb" strokeWidth="10" />
        <circle
          ref={circleRef}
          cx="60" cy="60" r={radius}
          fill="none"
          stroke={color}
          strokeWidth="10"
          strokeDasharray={circumference}
          strokeDashoffset={circumference}
          strokeLinecap="round"
          transform="rotate(-90 60 60)"
        />
      </svg>
      <div style={{ marginTop: '-90px', position: 'relative', zIndex: 1 }}
           className="text-center mb-16">
        <span className="text-4xl font-bold" style={{ color }}>{score}</span>
        <p className="text-xs text-gray-400">/100</p>
      </div>
      <span className="px-4 py-1 rounded-full text-sm font-medium mt-2"
            style={{ backgroundColor: `${color}20`, color: color, border: `1px solid ${color}40` }}>
        {grade}
      </span>
    </div>
  );
}