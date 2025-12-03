import pandas as pd
from typing import Dict, Any, List
from .logging_utils import logger


def analyze_data(df: pd.DataFrame) -> Dict[str, Any]:
    """
    Comprehensive data analysis with real insights, trends, and anomaly detection.
    Expected columns (flexible matching): Impressions, Clicks, Spend, Conversions, Location, Date/Time
    """
    # Normalize columns to lowercase for easier matching
    df.columns = df.columns.str.lower()

    # Map expected columns
    col_map = {
        'impressions': next((c for c in df.columns if 'impression' in c), None),
        'clicks': next((c for c in df.columns if 'click' in c), None),
        'spend': next((c for c in df.columns if 'spend' in c or 'cost' in c), None),
        'conversions': next((c for c in df.columns if 'conversion' in c), None),
        'location': next((c for c in df.columns if 'location' in c or 'city' in c or 'region' in c), None),
        'date': next((c for c in df.columns if 'date' in c or 'time' in c), None),
        'campaign': next((c for c in df.columns if 'campaign' in c), None)
    }

    # Core KPIs
    kpis = {
        "total_impressions": 0,
        "total_clicks": 0,
        "total_spend": 0.0,
        "total_conversions": 0,
        "ctr": 0.0,
        "cpc": 0.0,
        "cpa": 0.0,
        "roas": 0.0,  # Return on Ad Spend (if conversions represent revenue)
        "conversion_rate": 0.0,
    }

    if col_map['impressions']:
        kpis["total_impressions"] = int(df[col_map['impressions']].sum())

    if col_map['clicks']:
        kpis["total_clicks"] = int(df[col_map['clicks']].sum())

    if col_map['spend']:
        kpis["total_spend"] = float(df[col_map['spend']].sum())

    if col_map['conversions']:
        kpis["total_conversions"] = int(df[col_map['conversions']].sum())

    # Derived KPIs
    if kpis["total_impressions"] > 0:
        kpis["ctr"] = round((kpis["total_clicks"] / kpis["total_impressions"]) * 100, 2)

    if kpis["total_clicks"] > 0:
        kpis["cpc"] = round(kpis["total_spend"] / kpis["total_clicks"], 2)
        
    if kpis["total_conversions"] > 0:
        kpis["cpa"] = round(kpis["total_spend"] / kpis["total_conversions"], 2)
        kpis["conversion_rate"] = round((kpis["total_conversions"] / kpis["total_clicks"]) * 100, 2) if kpis["total_clicks"] > 0 else 0.0
        # ROAS: Assuming conversions could represent revenue; for proper ROAS, conversions should contain revenue values
        kpis["roas"] = round(kpis["total_conversions"] / kpis["total_spend"], 2) if kpis["total_spend"] > 0 else 0.0

    logger.data("Total Impressions", kpis["total_impressions"])
    logger.data("Total Clicks", kpis["total_clicks"])
    logger.data("Total Spend", f"${kpis['total_spend']:,.2f}")
    logger.data("CTR", f"{kpis['ctr']}%")
    logger.data("CPC", f"${kpis['cpc']}")
    logger.data("Conversions", kpis["total_conversions"])
    logger.data("Conversion Rate", f"{kpis['conversion_rate']}%")

    # Regional Analysis
    top_locations = []
    location_analysis = {}
    if col_map['location']:
        loc_group = df.groupby(col_map['location'])
        
        # Calculate metrics per location
        for location in loc_group.groups.keys():
            loc_data = df[df[col_map['location']] == location]
            loc_spend = float(loc_data[col_map['spend']].sum()) if col_map['spend'] else 0
            loc_impressions = int(loc_data[col_map['impressions']].sum()) if col_map['impressions'] else 0
            loc_clicks = int(loc_data[col_map['clicks']].sum()) if col_map['clicks'] else 0
            loc_conversions = int(loc_data[col_map['conversions']].sum()) if col_map['conversions'] else 0
            
            loc_ctr = round((loc_clicks / loc_impressions) * 100, 2) if loc_impressions > 0 else 0
            loc_cpc = round(loc_spend / loc_clicks, 2) if loc_clicks > 0 else 0
            
            location_analysis[location] = {
                "spend": loc_spend,
                "impressions": loc_impressions,
                "clicks": loc_clicks,
                "conversions": loc_conversions,
                "ctr": loc_ctr,
                "cpc": loc_cpc,
            }
            
            top_locations.append({
                "name": location,
                "value": loc_spend,
                "metric": "Spend",
                "impressions": loc_impressions,
                "ctr": loc_ctr,
            })

        # Sort by spend
        top_locations = sorted(top_locations, key=lambda x: x['value'], reverse=True)[:5]

    # Campaign Performance (if campaign column exists)
    campaign_performance = {}
    if col_map['campaign']:
        camp_group = df.groupby(col_map['campaign'])
        for campaign in camp_group.groups.keys():
            camp_data = df[df[col_map['campaign']] == campaign]
            camp_spend = float(camp_data[col_map['spend']].sum()) if col_map['spend'] else 0
            camp_impressions = int(camp_data[col_map['impressions']].sum()) if col_map['impressions'] else 0
            camp_clicks = int(camp_data[col_map['clicks']].sum()) if col_map['clicks'] else 0
            
            campaign_performance[campaign] = {
                "spend": camp_spend,
                "impressions": camp_impressions,
                "clicks": camp_clicks,
                "ctr": round((camp_clicks / camp_impressions) * 100, 2) if camp_impressions > 0 else 0,
            }

    # Temporal Analysis (daily trends)
    daily_trends = {}
    daily_efficiency = []
    if col_map['date']:
        try:
            df[col_map['date']] = pd.to_datetime(df[col_map['date']])
            daily_group = df.groupby(df[col_map['date']].dt.date)
            
            for date, data in daily_group:
                daily_spend = float(data[col_map['spend']].sum()) if col_map['spend'] else 0
                daily_impressions = int(data[col_map['impressions']].sum()) if col_map['impressions'] else 0
                daily_clicks = int(data[col_map['clicks']].sum()) if col_map['clicks'] else 0
                daily_conversions = int(data[col_map['conversions']].sum()) if col_map['conversions'] else 0
                
                daily_trends[str(date)] = {
                    "spend": daily_spend,
                    "impressions": daily_impressions,
                    "clicks": daily_clicks,
                    "conversions": daily_conversions,
                }
                
                daily_ctr = (daily_clicks / daily_impressions) * 100 if daily_impressions > 0 else 0
                daily_efficiency.append({
                    "date": str(date),
                    "ctr": round(daily_ctr, 2),
                    "spend": daily_spend,
                    "roi": round(daily_conversions / daily_spend, 2) if daily_spend > 0 else 0,
                })
        except Exception as e:
            logger.warning(f"Could not parse date column: {str(e)}")

    # Anomaly Detection
    anomalies = []
    if daily_efficiency and len(daily_efficiency) > 2:
        ctr_values = [d['ctr'] for d in daily_efficiency if d['ctr'] > 0]
        if ctr_values:
            avg_ctr = sum(ctr_values) / len(ctr_values)
            for day_data in daily_efficiency:
                if day_data['ctr'] > avg_ctr * 1.5:
                    anomalies.append(f"High CTR detected on {day_data['date']}: {day_data['ctr']}% (vs avg {avg_ctr:.2f}%)")
                elif day_data['ctr'] < avg_ctr * 0.5 and day_data['ctr'] > 0:
                    anomalies.append(f"Low CTR detected on {day_data['date']}: {day_data['ctr']}% (vs avg {avg_ctr:.2f}%)")

    # Performance Insights
    insights = []
    
    # Best performing location
    if top_locations:
        best_loc = top_locations[0]
        insights.append(f"Best performing region: {best_loc['name']} with ${best_loc['value']:,.0f} spend and {best_loc['ctr']}% CTR")
    
    # CTR insight
    if kpis['ctr'] > 5:
        insights.append(f"Excellent CTR of {kpis['ctr']}% indicates strong audience engagement")
    elif kpis['ctr'] > 2:
        insights.append(f"Solid CTR of {kpis['ctr']}% shows good campaign performance")
    elif kpis['ctr'] > 0:
        insights.append(f"CTR of {kpis['ctr']}% suggests optimization opportunities")
    
    # Conversion insight
    if kpis['conversion_rate'] > 5:
        insights.append(f"High conversion rate of {kpis['conversion_rate']}% demonstrates effective targeting")
    
    # Cost efficiency
    if kpis['cpc'] > 0:
        insights.append(f"Cost per click of ${kpis['cpc']:.2f} - evaluate against industry benchmarks")

    return {
        "kpis": kpis,
        "top_locations": top_locations,
        "location_analysis": location_analysis,
        "campaign_performance": campaign_performance,
        "daily_trends": daily_trends,
        "daily_efficiency": daily_efficiency,
        "anomalies": anomalies,
        "data_insights": insights,
        "raw_data_summary": df.describe().to_dict(),
        "total_rows": len(df),
    }
