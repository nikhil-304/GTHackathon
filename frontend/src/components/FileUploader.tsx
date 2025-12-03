import React, { useCallback, useState } from 'react';
import { Upload, FileText, CheckCircle, AlertCircle, Loader2 } from 'lucide-react';

interface FileUploaderProps {
  onUpload: (file: File) => Promise<void>;
}

export const FileUploader: React.FC<FileUploaderProps> = ({ onUpload }) => {
  const [isDragging, setIsDragging] = useState(false);
  const [file, setFile] = useState<File | null>(null);
  const [status, setStatus] = useState<'idle' | 'uploading' | 'success' | 'error'>('idle');
  const [error, setError] = useState<string>('');

  const handleDrag = useCallback((e: React.DragEvent) => {
    e.preventDefault();
    e.stopPropagation();
    if (e.type === 'dragenter' || e.type === 'dragover') {
      setIsDragging(true);
    } else if (e.type === 'dragleave') {
      setIsDragging(false);
    }
  }, []);

  const handleDrop = useCallback((e: React.DragEvent) => {
    e.preventDefault();
    e.stopPropagation();
    setIsDragging(false);

    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      handleFile(e.dataTransfer.files[0]);
    }
  }, []);

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files[0]) {
      handleFile(e.target.files[0]);
    }
  };

  const handleFile = async (file: File) => {
    if (file.type !== 'text/csv' && !file.name.endsWith('.csv')) {
      setError('Please upload a CSV file.');
      setStatus('error');
      return;
    }

    setFile(file);
    setStatus('uploading');
    setError('');

    try {
      await onUpload(file);
      setStatus('success');
    } catch (err) {
      console.error(err);
      setError('Upload failed. Please try again.');
      setStatus('error');
    }
  };

  return (
    <div className="w-full max-w-xl mx-auto">
      <div
        className={`relative border-2 border-dashed rounded-xl p-8 transition-all duration-200 ease-in-out text-center
          ${isDragging ? 'border-primary bg-blue-50' : 'border-gray-300 hover:border-primary/50'}
          ${status === 'error' ? 'border-red-300 bg-red-50' : ''}
          ${status === 'success' ? 'border-green-300 bg-green-50' : ''}
        `}
        onDragEnter={handleDrag}
        onDragLeave={handleDrag}
        onDragOver={handleDrag}
        onDrop={handleDrop}
      >
        <input
          type="file"
          className="absolute inset-0 w-full h-full opacity-0 cursor-pointer"
          onChange={handleChange}
          accept=".csv"
          disabled={status === 'uploading' || status === 'success'}
        />

        <div className="flex flex-col items-center justify-center space-y-4">
          {status === 'idle' && (
            <>
              <div className="p-4 bg-blue-100 rounded-full text-primary">
                <Upload size={32} />
              </div>
              <div>
                <p className="text-lg font-semibold text-gray-700">Drop your CSV here</p>
                <p className="text-sm text-gray-500">or click to browse</p>
              </div>
            </>
          )}

          {status === 'uploading' && (
            <>
              <Loader2 className="animate-spin text-primary" size={48} />
              <p className="text-gray-600">Uploading {file?.name}...</p>
            </>
          )}

          {status === 'success' && (
            <>
              <div className="p-4 bg-green-100 rounded-full text-green-600">
                <CheckCircle size={32} />
              </div>
              <div>
                <p className="text-lg font-semibold text-green-700">Upload Complete</p>
                <p className="text-sm text-green-600">{file?.name}</p>
              </div>
            </>
          )}

          {status === 'error' && (
            <>
              <div className="p-4 bg-red-100 rounded-full text-red-600">
                <AlertCircle size={32} />
              </div>
              <div>
                <p className="text-lg font-semibold text-red-700">Error</p>
                <p className="text-sm text-red-600">{error}</p>
              </div>
            </>
          )}
        </div>
      </div>
    </div>
  );
};
