import { Upload } from 'lucide-react';
import { useRef, useState } from 'react';

export function UploadDropzone({ onFile }: { onFile: (file: File) => void }) {
  const inputRef = useRef<HTMLInputElement>(null);
  const [active, setActive] = useState(false);
  return (
    <button
      type="button"
      onClick={() => inputRef.current?.click()}
      onDragOver={(event) => { event.preventDefault(); setActive(true); }}
      onDragLeave={() => setActive(false)}
      onDrop={(event) => {
        event.preventDefault();
        setActive(false);
        const file = event.dataTransfer.files.item(0);
        if (file) onFile(file);
      }}
      className={`flex min-h-36 w-full items-center justify-center rounded-lg border border-dashed p-6 text-left transition ${active ? 'border-accent bg-blue-50 dark:bg-blue-950/30' : 'border-slate-300 bg-white dark:border-slate-700 dark:bg-slate-900'}`}
    >
      <input ref={inputRef} type="file" accept=".csv,.xlsx,.xls" className="hidden" onChange={(event) => event.target.files?.[0] && onFile(event.target.files[0])} />
      <div className="flex items-center gap-4">
        <span className="rounded-lg bg-blue-50 p-3 text-accent dark:bg-blue-950/40"><Upload /></span>
        <span>
          <span className="block font-medium text-ink dark:text-white">Upload historical financials</span>
          <span className="text-sm text-slate-500">CSV or XLSX with date, category, revenue, expenses, room revenue</span>
        </span>
      </div>
    </button>
  );
}
