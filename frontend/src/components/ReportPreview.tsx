import React from "react";
import type { Insights } from "../types";
import { Lightbulb, TrendingUp, AlertTriangle } from "lucide-react";

interface ReportPreviewProps {
  insights: Insights;
}

export const ReportPreview: React.FC<ReportPreviewProps> = ({ insights }) => {
  return (
    <div className="space-y-6 animate-fade-in">
      <div className="bg-white rounded-xl shadow-sm border border-gray-100 p-6">
        <h3 className="text-xl font-bold text-gray-900 mb-4">
          Executive Summary
        </h3>
        <p className="text-gray-700 leading-relaxed">
          {insights.executive_summary}
        </p>
      </div>

      <div className="grid md:grid-cols-2 gap-6">
        <div className="bg-orange-50 rounded-lg shadow-sm border border-orange-200 p-6">
          <div className="flex items-center space-x-2 mb-4">
            <TrendingUp className="text-[#FF6B35]" size={20} />
            <h3 className="text-lg font-bold text-gray-900">Key Insights</h3>
          </div>
          <ul className="space-y-3">
            {insights.insights.map((item, idx) => (
              <li key={idx} className="flex items-start space-x-2">
                <span className="w-2 h-2 rounded-full bg-[#FF6B35] mt-1.5 flex-shrink-0" />
                <span className="text-gray-700 text-sm">{item}</span>
              </li>
            ))}
          </ul>
        </div>

        <div className="bg-blue-50 rounded-lg shadow-sm border border-blue-200 p-6">
          <div className="flex items-center space-x-2 mb-4">
            <Lightbulb className="text-[#004E89]" size={20} />
            <h3 className="text-lg font-bold text-gray-900">Recommendations</h3>
          </div>
          <ul className="space-y-3">
            {insights.recommendations.map((item, idx) => (
              <li key={idx} className="flex items-start space-x-2">
                <span className="w-2 h-2 rounded-full bg-[#004E89] mt-1.5 flex-shrink-0" />
                <span className="text-gray-700 text-sm">{item}</span>
              </li>
            ))}
          </ul>
        </div>
      </div>

      {insights.anomalies && insights.anomalies.length > 0 && (
        <div className="bg-amber-50 rounded-xl border border-amber-100 p-6">
          <div className="flex items-center space-x-2 mb-4">
            <AlertTriangle className="text-amber-600" />
            <h3 className="text-lg font-bold text-gray-900">
              Detected Anomalies
            </h3>
          </div>
          <ul className="space-y-2">
            {insights.anomalies.map((item, idx) => (
              <li key={idx} className="text-gray-700 text-sm">
                {item}
              </li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
};
