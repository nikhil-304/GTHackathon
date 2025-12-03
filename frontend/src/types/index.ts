export interface KPI {
  total_impressions: number;
  total_clicks: number;
  total_spend: number;
  total_conversions: number;
  ctr: number;
  cpc: number;
  cpa: number;
}

export interface Insights {
  executive_summary: string;
  insights: string[];
  recommendations: string[];
  anomalies: string[];
}

export interface GenerateResponse {
  report_id: string;
  file_type: string;
  preview_insights: Insights;
}
