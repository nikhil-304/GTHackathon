import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
from pathlib import Path
from typing import List
import uuid
from .logging_utils import logger

def generate_charts(df: pd.DataFrame, output_dir: Path) -> List[str]:
    """
    Generates professional chart images from the DataFrame.
    Returns a list of absolute file paths to the generated images.
    Includes multiple chart types: time series, locations, daily trends, and KPI metrics.
    """
    chart_paths = []
    output_dir.mkdir(parents=True, exist_ok=True)

    # Normalize columns
    df.columns = df.columns.str.lower()

    # Identify columns
    date_col = next((c for c in df.columns if 'date' in c or 'time' in c), None)
    spend_col = next((c for c in df.columns if 'spend' in c or 'cost' in c), None)
    imp_col = next((c for c in df.columns if 'impression' in c), None)
    click_col = next((c for c in df.columns if 'click' in c), None)
    loc_col = next((c for c in df.columns if 'location' in c or 'city' in c), None)
    conv_col = next((c for c in df.columns if 'conversion' in c), None)
    camp_col = next((c for c in df.columns if 'campaign' in c), None)

    logger.section("📈 GENERATING VISUALIZATIONS")

    # Chart 1: Time Series - Daily Spend
    if date_col and spend_col:
        try:
            df[date_col] = pd.to_datetime(df[date_col])
            daily_data = df.groupby(date_col)[spend_col].sum().reset_index()
            daily_data = daily_data.sort_values(date_col)

            fig = px.line(
                daily_data, 
                x=date_col, 
                y=spend_col, 
                title='Daily Campaign Spend Over Time',
                markers=True,
                line_shape='linear'
            )
            fig.update_layout(
                hovermode='x unified',
                plot_bgcolor='rgba(240,240,240,0.5)',
                paper_bgcolor='white'
            )
            
            filename = f"chart_daily_spend_{uuid.uuid4().hex[:8]}.png"
            path = output_dir / filename
            fig.write_image(str(path), engine="kaleido", width=1000, height=600)
            chart_paths.append(str(path))
            logger.chart_generated("Daily Spend Trend", filename)
        except Exception as e:
            logger.warning(f"Failed to generate daily spend chart: {e}")

    # Chart 2: Time Series - Daily Impressions
    if date_col and imp_col:
        try:
            df[date_col] = pd.to_datetime(df[date_col])
            daily_data = df.groupby(date_col)[imp_col].sum().reset_index()
            daily_data = daily_data.sort_values(date_col)

            fig = px.line(
                daily_data, 
                x=date_col, 
                y=imp_col, 
                title='Daily Impressions Delivered',
                markers=True,
                line_shape='linear'
            )
            fig.update_layout(
                hovermode='x unified',
                plot_bgcolor='rgba(240,240,240,0.5)',
                paper_bgcolor='white'
            )
            
            filename = f"chart_daily_impressions_{uuid.uuid4().hex[:8]}.png"
            path = output_dir / filename
            fig.write_image(str(path), engine="kaleido", width=1000, height=600)
            chart_paths.append(str(path))
            logger.chart_generated("Daily Impressions Trend", filename)
        except Exception as e:
            logger.warning(f"Failed to generate impressions chart: {e}")

    # Chart 3: Top Locations by Spend (Bar Chart)
    if loc_col and spend_col:
        try:
            loc_data = df.groupby(loc_col)[spend_col].sum().sort_values(ascending=False).head(10).reset_index()

            fig = px.bar(
                loc_data, 
                x=loc_col, 
                y=spend_col, 
                title='Top 10 Locations by Spend',
                color=spend_col,
                color_continuous_scale='Viridis'
            )
            fig.update_layout(
                showlegend=False,
                plot_bgcolor='rgba(240,240,240,0.5)',
                paper_bgcolor='white'
            )
            
            filename = f"chart_locations_{uuid.uuid4().hex[:8]}.png"
            path = output_dir / filename
            fig.write_image(str(path), engine="kaleido", width=1000, height=600)
            chart_paths.append(str(path))
            logger.chart_generated("Top Locations by Spend", filename)
        except Exception as e:
            logger.warning(f"Failed to generate location chart: {e}")

    # Chart 4: Location Performance - CTR Comparison
    if loc_col and imp_col and click_col:
        try:
            loc_perf = df.groupby(loc_col).agg({
                imp_col: 'sum',
                click_col: 'sum'
            }).reset_index()
            loc_perf['ctr'] = (loc_perf[click_col] / loc_perf[imp_col] * 100).round(2)
            loc_perf = loc_perf.sort_values('ctr', ascending=False).head(10)

            fig = px.bar(
                loc_perf, 
                x=loc_col, 
                y='ctr', 
                title='Click-Through Rate (CTR) by Location',
                color='ctr',
                color_continuous_scale='RdYlGn'
            )
            fig.update_layout(
                showlegend=False,
                plot_bgcolor='rgba(240,240,240,0.5)',
                paper_bgcolor='white'
            )
            
            filename = f"chart_location_ctr_{uuid.uuid4().hex[:8]}.png"
            path = output_dir / filename
            fig.write_image(str(path), engine="kaleido", width=1000, height=600)
            chart_paths.append(str(path))
            logger.chart_generated("Location CTR Performance", filename)
        except Exception as e:
            logger.warning(f"Failed to generate location CTR chart: {e}")

    # Chart 5: Campaign Performance Comparison
    if camp_col and spend_col:
        try:
            camp_data = df.groupby(camp_col)[spend_col].sum().sort_values(ascending=False).head(8).reset_index()

            fig = px.bar(
                camp_data, 
                x=camp_col, 
                y=spend_col, 
                title='Campaign Performance by Spend',
                color=spend_col,
                color_continuous_scale='Blues'
            )
            fig.update_layout(
                showlegend=False,
                plot_bgcolor='rgba(240,240,240,0.5)',
                paper_bgcolor='white'
            )
            
            filename = f"chart_campaigns_{uuid.uuid4().hex[:8]}.png"
            path = output_dir / filename
            fig.write_image(str(path), engine="kaleido", width=1000, height=600)
            chart_paths.append(str(path))
            logger.chart_generated("Campaign Performance", filename)
        except Exception as e:
            logger.warning(f"Failed to generate campaign chart: {e}")

    # Chart 6: Conversion Funnel (if conversions data exists)
    if imp_col and click_col and conv_col:
        try:
            total_imp = df[imp_col].sum()
            total_click = df[click_col].sum()
            total_conv = df[conv_col].sum()

            funnel_data = pd.DataFrame({
                'Stage': ['Impressions', 'Clicks', 'Conversions'],
                'Count': [total_imp, total_click, total_conv]
            })

            fig = px.funnel(
                funnel_data,
                x='Count',
                y='Stage',
                title='Conversion Funnel Analysis',
                color='Count',
                color_continuous_scale='Greens'
            )
            fig.update_layout(
                plot_bgcolor='rgba(240,240,240,0.5)',
                paper_bgcolor='white'
            )
            
            filename = f"chart_funnel_{uuid.uuid4().hex[:8]}.png"
            path = output_dir / filename
            fig.write_image(str(path), engine="kaleido", width=1000, height=600)
            chart_paths.append(str(path))
            logger.chart_generated("Conversion Funnel", filename)
        except Exception as e:
            logger.warning(f"Failed to generate funnel chart: {e}")

    # Chart 7: Spend vs Conversions Scatter (if both exist)
    if spend_col and conv_col and loc_col:
        try:
            scatter_data = df.groupby(loc_col).agg({
                spend_col: 'sum',
                conv_col: 'sum'
            }).reset_index()

            fig = px.scatter(
                scatter_data,
                x=spend_col,
                y=conv_col,
                size=spend_col,
                hover_name=loc_col,
                title='Spend vs Conversions by Location',
                color=conv_col,
                color_continuous_scale='Turbo'
            )
            fig.update_layout(
                plot_bgcolor='rgba(240,240,240,0.5)',
                paper_bgcolor='white'
            )
            
            filename = f"chart_spend_conv_{uuid.uuid4().hex[:8]}.png"
            path = output_dir / filename
            fig.write_image(str(path), engine="kaleido", width=1000, height=600)
            chart_paths.append(str(path))
            logger.chart_generated("Spend vs Conversions Scatter", filename)
        except Exception as e:
            logger.warning(f"Failed to generate scatter chart: {e}")

    logger.success(f"✅ Generated {len(chart_paths)} visualizations")
    return chart_paths
