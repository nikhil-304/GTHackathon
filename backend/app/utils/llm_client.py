import os
import json
import google.generativeai as genai
from typing import Dict, Any
from dotenv import load_dotenv
from .logging_utils import logger

# Load environment variables from .env file
load_dotenv()

# Configure API Key
API_KEY = os.getenv("GOOGLE_API_KEY")
if API_KEY:
    genai.configure(api_key=API_KEY)


def generate_insights(
    kpis: Dict[str, Any], analysis_result: Dict[str, Any]
) -> Dict[str, Any]:
    """
    Generates insights using Google Gemini API or data-driven fallback.
    Returns insights with a flag indicating the source (AI or data-driven).
    """
    prompt = f"""
You are an AdTech analytics specialist for GroundTruth AI.
Based on the provided KPIs and analysis, generate:

- executive_summary (4–6 sentences about campaign performance)
- insights (up to 6 key findings as bullet points)
- recommendations (up to 4 actionable suggestions)
- anomalies (list of unusual patterns, or empty list)

Return ONLY valid JSON with these exact keys.

KPIs: {json.dumps(kpis)}
Analysis: {json.dumps(analysis_result)}
"""

    if API_KEY:
        logger.info("🤖 Attempting Google Gemini API for AI-powered analysis...")
        try:
            model = genai.GenerativeModel("gemini-pro")
            logger.processing_event("Gemini API", "processing")
            response = model.generate_content(prompt)
            text = response.text
            logger.success("✅ Received AI analysis from Gemini")

            # Clean up markdown code blocks if present
            if text.startswith("```json"):
                text = text[7:]
            if text.endswith("```"):
                text = text[:-3]

            result = json.loads(text.strip())
            result["source"] = "ai"
            result["is_ai_generated"] = True
            logger.info("✅ AI insights parsed successfully")
            return result
        except Exception as e:
            logger.api_fallback(f"Gemini API Error: {str(e)}")

    # Data-driven fallback insights (based on actual analysis)
    logger.info("📊 Using data-driven insights from analysis (no API key configured)")
    
    # Extract real insights from analysis
    data_insights = analysis_result.get("data_insights", [])
    anomalies = analysis_result.get("anomalies", [])
    location_analysis = analysis_result.get("location_analysis", {})
    campaign_performance = analysis_result.get("campaign_performance", {})
    
    # Build comprehensive executive summary from actual data
    summary_parts = []
    
    # Campaign performance overview
    if kpis["total_spend"] > 0:
        summary_parts.append(
            f"The campaign invested ${kpis['total_spend']:,.2f} to generate "
            f"{kpis['total_impressions']:,} impressions and {kpis['total_clicks']:,} clicks."
        )
    
    # CTR performance
    if kpis["ctr"] > 0:
        performance_level = "excellent" if kpis["ctr"] > 5 else "solid" if kpis["ctr"] > 2 else "moderate"
        summary_parts.append(f"The {performance_level} CTR of {kpis['ctr']}% indicates audience engagement levels.")
    
    # Conversion performance
    if kpis["conversion_rate"] > 0:
        summary_parts.append(
            f"With {kpis['total_conversions']:,} conversions, the campaign achieved a "
            f"{kpis['conversion_rate']}% conversion rate, resulting in a "
            f"${kpis['cpa']:.2f} cost per acquisition."
        )
    
    # Cost efficiency
    if kpis["cpc"] > 0:
        summary_parts.append(f"Average cost per click was ${kpis['cpc']:.2f}, indicating the campaign's cost efficiency.")
    
    # Geographic insights
    if location_analysis:
        best_location = max(location_analysis.items(), key=lambda x: x[1]["spend"])
        summary_parts.append(
            f"{best_location[0]} emerged as the strongest performing region with "
            f"${best_location[1]['spend']:,.0f} in spend and {best_location[1]['ctr']}% CTR."
        )
    
    executive_summary = " ".join(summary_parts) if summary_parts else "Campaign analysis completed."
    
    # Build insights from analysis
    fallback_insights = data_insights.copy() if data_insights else []
    
    # Add location-based insights
    if location_analysis:
        locations_sorted = sorted(location_analysis.items(), key=lambda x: x[1]["spend"], reverse=True)
        if len(locations_sorted) > 1:
            worst_loc = locations_sorted[-1]
            best_loc = locations_sorted[0]
            spend_diff = ((best_loc[1]["spend"] - worst_loc[1]["spend"]) / worst_loc[1]["spend"] * 100) if worst_loc[1]["spend"] > 0 else 0
            fallback_insights.append(f"Geographic variance: {best_loc[0]} outperformed {worst_loc[0]} by {spend_diff:.0f}% in spend efficiency")
    
    # Add campaign performance insights
    if campaign_performance:
        campaigns_sorted = sorted(campaign_performance.items(), key=lambda x: x[1]["ctr"], reverse=True)
        if len(campaigns_sorted) > 1:
            best_camp = campaigns_sorted[0]
            fallback_insights.append(f"Top performing campaign: {best_camp[0]} with {best_camp[1]['ctr']}% CTR")
    
    # Build recommendations
    recommendations = []
    
    # Geographic recommendations
    if location_analysis and len(location_analysis) > 1:
        locations_sorted = sorted(location_analysis.items(), key=lambda x: x[1]["ctr"], reverse=True)
        best_loc = locations_sorted[0]
        recommendations.append(f"Increase budget allocation to {best_loc[0]} due to {best_loc[1]['ctr']}% CTR performance")
    
    # CTR optimization
    if kpis["ctr"] < 2:
        recommendations.append("Review creative assets and targeting parameters to improve CTR")
    elif kpis["ctr"] > 3:
        recommendations.append(f"Creative assets performing well at {kpis['ctr']}% CTR - consider scaling budget")
    
    # Conversion optimization
    if kpis["conversion_rate"] > 0:
        if kpis["conversion_rate"] < 1:
            recommendations.append("Optimize landing pages and conversion funnel to improve conversion rates")
        else:
            recommendations.append(f"Strong conversion rate of {kpis['conversion_rate']}% - document and replicate winning tactics")
    
    # Cost efficiency
    if kpis["cpc"] > 0:
        recommendations.append(f"Monitor CPC trend at ${kpis['cpc']:.2f} against industry benchmarks for your vertical")
    
    # Limit to 4 recommendations
    recommendations = recommendations[:4]

    return {
        "executive_summary": executive_summary,
        "insights": fallback_insights[:6],  # Limit to 6 insights
        "recommendations": recommendations,
        "anomalies": anomalies,
        "source": "data_analysis",
        "is_ai_generated": False,
        "note": "Data-driven analysis - for enhanced AI-powered insights, configure GOOGLE_API_KEY in .env",
    }
