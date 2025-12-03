import React, { useState } from "react";
import { FileUploader } from "../components/FileUploader";
import { ReportPreview } from "../components/ReportPreview";
import { api } from "../services/api";
import type { GenerateResponse } from "../types";
import { FileText, Download, Loader2, Sparkles } from "lucide-react";

export const Home: React.FC = () => {
  const [fileId, setFileId] = useState<string | null>(null);
  const [isGenerating, setIsGenerating] = useState(false);
  const [report, setReport] = useState<GenerateResponse | null>(null);
  const [error, setError] = useState<string>("");

  const handleUpload = async (file: File) => {
    try {
      const id = await api.uploadCSV(file);
      setFileId(id);
      setReport(null); // Reset previous report
      setError("");
    } catch (err) {
      setError("Failed to upload file.");
    }
  };

  const handleGenerate = async () => {
    if (!fileId) return;

    setIsGenerating(true);
    setError("");

    try {
      const data = await api.generateReport(fileId);
      setReport(data);
    } catch (err) {
      console.error(err);
      setError("Failed to generate report. Please try again.");
    } finally {
      setIsGenerating(false);
    }
  };

  const handleDownload = async () => {
    if (!report) return;
    const filename = report.report_id;
    const url = api.getDownloadUrl(filename);

    // Create a temporary link and trigger download
    const link = document.createElement("a");
    link.href = url;
    link.download = filename;
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
  };

  return (
    <div className="min-h-screen bg-gray-50 py-12 px-4 sm:px-6 lg:px-8">
      <div className="max-w-4xl mx-auto space-y-8">
        {/* Header */}
        <div className="text-center space-y-6">
          <div className="flex justify-center">
            <img
              src="/groundtruth-logo.svg"
              alt="GroundTruth AI"
              className="h-16 w-auto"
            />
          </div>
          <div>
            <h1 className="text-4xl font-bold text-gray-900 tracking-tight">
              Campaign Analytics Report
            </h1>
            <p className="text-lg text-gray-600 max-w-2xl mx-auto mt-3">
              AI-Powered insights for your marketing campaigns
            </p>
          </div>
        </div>

        {/* Main Content */}
        <div className="space-y-8">
          <FileUploader onUpload={handleUpload} />

          {error && (
            <div className="p-4 bg-red-50 text-red-700 rounded-lg text-center">
              {error}
            </div>
          )}

          {fileId && !report && (
            <div className="flex justify-center animate-fade-in">
              <button
                onClick={handleGenerate}
                disabled={isGenerating}
                className={`
                  flex items-center space-x-2 px-8 py-4 rounded-lg text-lg font-semibold text-white shadow-md transition-all hover:shadow-lg
                  ${
                    isGenerating
                      ? "bg-gray-400 cursor-not-allowed"
                      : "bg-[#24D3AE] hover:bg-[#1FB89A]"
                  }
                `}
              >
                {isGenerating ? (
                  <>
                    <Loader2 className="animate-spin" />
                    <span>Analyzing Data...</span>
                  </>
                ) : (
                  <>
                    <FileText />
                    <span>Generate Report</span>
                  </>
                )}
              </button>
            </div>
          )}

          {report && (
            <div className="space-y-8 animate-fade-in-up">
              <div className="flex justify-between items-center border-b border-gray-200 pb-4">
                <h2 className="text-2xl font-bold text-gray-900">
                  Analysis Results
                </h2>
                <button
                  onClick={handleDownload}
                  className="flex items-center space-x-2 px-5 py-2.5 bg-[#24D3AE] text-white rounded-lg hover:bg-[#1FB89A] transition-colors shadow-md font-semibold"
                >
                  <Download size={18} />
                  <span>Download Report</span>
                </button>
              </div>

              <ReportPreview insights={report.preview_insights} />
            </div>
          )}
        </div>
      </div>
    </div>
  );
};
