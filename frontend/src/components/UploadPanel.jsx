import { useState, useCallback } from 'react';

export default function UploadPanel({ file, jobDescription, onFileChange, onJDChange }) {
  const [isDragging, setIsDragging] = useState(false);

  const handleDrop = useCallback((e) => {
    e.preventDefault();
    setIsDragging(false);
    const dropped = e.dataTransfer.files[0];
    if (dropped && (dropped.name.endsWith('.pdf') || dropped.name.endsWith('.docx'))) {
      onFileChange(dropped);
    } else {
      alert('Only PDF or DOCX files allowed!');
    }
  }, [onFileChange]);

  const cardStyle = {
    background: 'rgba(255, 255, 255, 0.03)',
    backdropFilter: 'blur(20px)',
    border: '1px solid rgba(255, 255, 255, 0.08)',
    borderRadius: '1rem',
    padding: '1.5rem',
    fontFamily: 'Playfair Display, Times New Roman, serif'
  };

  return (
    <div className="grid grid-cols-1 md:grid-cols-2 gap-6">

      {/* Resume Upload */}
      <div style={cardStyle} className="fade-in-up">
        <h3 className="text-sm font-medium text-gray-400 mb-4 flex items-center gap-2">
          📄 Resume Document
        </h3>

        <div
          onDrop={handleDrop}
          onDragOver={(e) => { e.preventDefault(); setIsDragging(true); }}
          onDragLeave={() => setIsDragging(false)}
          onClick={() => document.getElementById('fileInput').click()}
          className="cursor-pointer transition-all duration-300"
          style={{
            border: `2px dashed ${isDragging ? '#10b981' : 'rgba(255,255,255,0.15)'}`,
            borderRadius: '0.75rem',
            padding: '2rem',
            textAlign: 'center',
            background: isDragging ? 'rgba(16, 185, 129, 0.05)' : 'transparent',
          }}
        >
          <div className="text-4xl mb-3">☁️</div>
          <p className="text-sm font-medium text-gray-200">
            {isDragging ? 'Drop it here!' : 'Drag & drop your resume'}
          </p>
          <p className="text-xs text-gray-500 mt-1">PDF or DOCX — max 5MB</p>

          {file && (
            <div className="mt-3 inline-flex items-center gap-2 px-3 py-1 rounded-full text-xs"
                 style={{
                   background: 'rgba(16, 185, 129, 0.1)',
                   border: '1px solid rgba(16, 185, 129, 0.3)',
                   color: '#10b981'
                 }}>
              ✅ {file.name}
            </div>
          )}
        </div>

        <input
          id="fileInput"
          type="file"
          accept=".pdf,.docx"
          className="hidden"
          onChange={(e) => onFileChange(e.target.files[0])}
        />
      </div>

      {/* Job Description */}
      <div style={cardStyle} className="fade-in-up">
        <h3 className="text-sm font-medium text-gray-400 mb-4 flex items-center gap-2">
          💼 Job Description
        </h3>
        <textarea
          value={jobDescription}
          onChange={(e) => onJDChange(e.target.value)}
          placeholder="Paste the full job description here..."
          className="w-full h-48 text-sm resize-none focus:outline-none transition-all duration-300"
          style={{
            background: 'rgba(255,255,255,0.03)',
            border: '1px solid rgba(255,255,255,0.1)',
            borderRadius: '0.75rem',
            padding: '0.75rem',
            color: '#e2e8f0',
            fontFamily: 'Playfair Display, Times New Roman, serif',
          }}
          onFocus={(e) => e.target.style.borderColor = 'rgba(16, 185, 129, 0.5)'}
          onBlur={(e) => e.target.style.borderColor = 'rgba(255,255,255,0.1)'}
        />
        <p className="text-xs text-gray-500 mt-2">
          {jobDescription.split(/\s+/).filter(Boolean).length} words
        </p>
      </div>

    </div>
  );
}