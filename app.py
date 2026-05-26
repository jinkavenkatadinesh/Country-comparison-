import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# ==========================================
# PAGE CONFIG & SEO METADATA
# ==========================================
st.set_page_config(
    page_title="Global Development Insights Dashboard",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# CUSTOM PREMIUM CSS INJECTION
# ==========================================
st.markdown("""
<style>
    /* Google Font Import */
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&display=swap');

    /* Global Typography & Font Overrides */
    html, body, [class*="css"] {
        font-family: 'Outfit', sans-serif;
    }

    /* Custom Glassmorphism Metric Cards */
    .metric-card {
        background: rgba(26, 29, 41, 0.7);
        border-radius: 16px;
        padding: 24px;
        border: 1px solid rgba(108, 99, 255, 0.2);
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
        backdrop-filter: blur(8px);
        -webkit-backdrop-filter: blur(8px);
        transition: all 0.3s ease-in-out;
        margin-bottom: 20px;
    }
    
    .metric-card:hover {
        border-color: rgba(255, 101, 132, 0.5);
        transform: translateY(-5px);
        box-shadow: 0 12px 40px 0 rgba(108, 99, 255, 0.2);
    }
    
    .metric-label {
        font-size: 14px;
        text-transform: uppercase;
        letter-spacing: 1.5px;
        color: #A0A5C1;
        font-weight: 600;
        margin-bottom: 8px;
    }
    
    .metric-value {
        font-size: 36px;
        font-weight: 800;
        background: linear-gradient(135deg, #FAFAFA 0%, #A0A5C1 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        line-height: 1.2;
    }
    
    .metric-delta {
        font-size: 14px;
        font-weight: 600;
        margin-top: 6px;
        display: flex;
        align-items: center;
    }
    
    .delta-up {
        color: #06D6A0;
    }
    
    .delta-down {
        color: #FF6584;
    }

    /* Glowing Title Styling */
    .glow-text {
        font-size: 46px;
        font-weight: 800;
        background: linear-gradient(135deg, #6C63FF 0%, #FF6584 50%, #FFD166 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 5px;
        letter-spacing: -1px;
    }

    .subtitle-text {
        color: #A0A5C1;
        font-size: 16px;
        font-weight: 300;
        margin-bottom: 30px;
    }

    /* Tab Custom Styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
        background-color: #1A1D29;
        padding: 8px;
        border-radius: 12px;
        border: 1px solid rgba(108, 99, 255, 0.1);
    }

    .stTabs [data-baseweb="tab"] {
        padding: 10px 20px;
        border-radius: 8px;
        color: #A0A5C1;
        font-weight: 600;
        transition: all 0.2s ease;
    }

    .stTabs [aria-selected="true"] {
        background-color: #6C63FF !important;
        color: white !important;
        box-shadow: 0 4px 15px rgba(108, 99, 255, 0.4);
    }

    /* Custom sidebar style */
    .css-1d391kg {
        background-color: #0E1117;
    }
    
    /* Scrollbar Styling */
    ::-webkit-scrollbar {
        width: 8px;
        height: 8px;
    }
    ::-webkit-scrollbar-track {
        background: #0E1117;
    }
    ::-webkit-scrollbar-thumb {
        background: #1A1D29;
        border-radius: 4px;
        border: 1px solid rgba(108, 99, 255, 0.2);
    }
    ::-webkit-scrollbar-thumb:hover {
        background: #6C63FF;
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# DATA LOADING & CACHING
# ==========================================
@st.cache_data
def get_gapminder_data():
    df = px.data.gapminder()
    # Add coordinates or helper classifications if needed
    return df

try:
    df_raw = get_gapminder_data()
except Exception as e:
    st.error(f"Error loading Gapminder dataset: {e}")
    st.stop()

# ==========================================
# SIDEBAR CONTROLS
# ==========================================
with st.sidebar:
    st.markdown("<h2 style='font-weight: 800; color: #6C63FF; margin-bottom: 5px;'>🌍 Navigator</h2>", unsafe_allow_html=True)
    st.markdown("<p style='color: #A0A5C1; font-size: 13px; margin-bottom: 25px;'>Filter and manipulate dataset dimensions in real-time.</p>", unsafe_allow_html=True)
    
    # Year Selection Slider
    available_years = sorted(list(df_raw['year'].unique()))
    selected_year = st.slider(
        "Select Snapshot Year",
        min_value=int(min(available_years)),
        max_value=int(max(available_years)),
        value=int(max(available_years)),
        step=5,
        help="Adjust this slider to change the time snapshot for the KPI metrics and the global choropleth map."
    )
    
    # Continent Filter
    all_continents = sorted(list(df_raw['continent'].unique()))
    selected_continents = st.multiselect(
        "Select Continents",
        options=all_continents,
        default=all_continents,
        help="Select which continents to include in the visual analysis and raw data view."
    )
    
    st.markdown("<hr style='border-color: rgba(108, 99, 255, 0.1); margin: 25px 0;'>", unsafe_allow_html=True)
    
    # About Section
    st.markdown("<h4 style='font-weight: 600; color: #FAFAFA;'>About the App</h4>", unsafe_allow_html=True)
    st.markdown(
        """
        This dashboard visualizes public data from the **Gapminder Foundation**, tracking key metrics for human development:
        - **Life Expectancy** (health)
        - **GDP per Capita** (wealth)
        - **Population** (demographics)
        
        *Built with Streamlit and Plotly for high-performance interactive data storytelling.*
        """,
        unsafe_allow_html=True
    )
    
    st.markdown("<p style='font-size: 11px; color: #6C63FF; margin-top: 30px;'>Developed with ♥ in Antigravity</p>", unsafe_allow_html=True)

# Filter dataset based on sidebar options
df_filtered = df_raw[df_raw['continent'].isin(selected_continents)]
df_year = df_filtered[df_filtered['year'] == selected_year]
df_1952 = df_filtered[df_filtered['year'] == 1952]

# ==========================================
# HEADER SECTION
# ==========================================
st.markdown("<div class='glow-text'>Global Development Insights</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle-text'>An interactive exploration of global life expectancy, wealth, and population growth (1952 - 2007)</div>", unsafe_allow_html=True)

# ==========================================
# METRIC CARDS (KPI GRID)
# ==========================================
col1, col2, col3 = st.columns(3)

# 1. Life Expectancy KPI
avg_life_exp = df_year['lifeExp'].mean()
avg_life_exp_1952 = df_1952['lifeExp'].mean()
life_exp_delta = avg_life_exp - avg_life_exp_1952
life_exp_pct = (life_exp_delta / avg_life_exp_1952) * 100

with col1:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">Avg Life Expectancy</div>
        <div class="metric-value">{avg_life_exp:.1f} Yrs</div>
        <div class="metric-delta delta-up">
            ▲ {life_exp_delta:+.1f} yrs ({life_exp_pct:+.1f}%) vs 1952
        </div>
    </div>
    """, unsafe_allow_html=True)

# 2. GDP per Capita KPI (Population-weighted mean)
total_pop_year = df_year['pop'].sum()
avg_gdp = np.average(df_year['gdpPercap'], weights=df_year['pop']) if not df_year.empty else 0
avg_gdp_1952 = np.average(df_1952['gdpPercap'], weights=df_1952['pop']) if not df_1952.empty else 1
gdp_delta = avg_gdp - avg_gdp_1952
gdp_pct = (gdp_delta / avg_gdp_1952) * 100

with col2:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">Weighted Avg GDP per Capita</div>
        <div class="metric-value">${avg_gdp:,.0f}</div>
        <div class="metric-delta delta-up">
            ▲ ${gdp_delta:+,.0f} ({gdp_pct:+.1f}%) vs 1952
        </div>
    </div>
    """, unsafe_allow_html=True)

# 3. Total Population KPI
total_pop_1952 = df_1952['pop'].sum()
pop_delta = total_pop_year - total_pop_1952
pop_pct = (pop_delta / total_pop_1952) * 100

with col3:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">Total Selected Population</div>
        <div class="metric-value">{total_pop_year / 1e9:.2f} B</div>
        <div class="metric-delta delta-up">
            ▲ {(pop_delta / 1e6):+,.1f}M ({pop_pct:+.1f}%) vs 1952
        </div>
    </div>
    """, unsafe_allow_html=True)

# ==========================================
# MAIN INTERACTIVE TABS
# ==========================================
tab_trends, tab_comparison, tab_data = st.tabs([
    "📈 Global Macro Trends", 
    "⚔️ Country Comparison Deep Dive", 
    "📋 Detailed Dataset Explorer"
])

# ------------------------------------------
# TAB 1: GLOBAL MACRO TRENDS
# ------------------------------------------
with tab_trends:
    st.markdown("<h3 style='font-weight: 600; margin-top: 15px;'>World Snapshot ({})</h3>".format(selected_year), unsafe_allow_html=True)
    st.markdown("<p style='color: #A0A5C1; font-size: 14px; margin-bottom: 20px;'>Hover over countries to reveal micro-details, or adjust variables to filter.</p>", unsafe_allow_html=True)
    
    col_map_sel, col_empty = st.columns([1, 3])
    with col_map_sel:
        map_metric = st.selectbox(
            "Choropleth Map Metric",
            options=["lifeExp", "gdpPercap", "pop"],
            format_func=lambda x: "Life Expectancy" if x == "lifeExp" else "GDP per Capita" if x == "gdpPercap" else "Population",
            key="map_metric_sel"
        )
    
    # Custom color palette matching the dashboard styling
    color_scale = px.colors.sequential.Viridis if map_metric == "lifeExp" else px.colors.sequential.Plasma if map_metric == "gdpPercap" else px.colors.sequential.Cividis
    
    # Choropleth Map
    fig_map = px.choropleth(
        df_year,
        locations="iso_alpha",
        color=map_metric,
        hover_name="country",
        hover_data={"lifeExp": ":.1f", "gdpPercap": ":$,.0f", "pop": ":,d", "iso_alpha": False},
        color_continuous_scale=color_scale,
        labels={"lifeExp": "Life Expectancy", "gdpPercap": "GDP per Capita (USD)", "pop": "Population"}
    )
    
    fig_map.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#FAFAFA'),
        geo=dict(
            showframe=False,
            showcoastlines=True,
            projection_type='natural earth',
            bgcolor='rgba(0,0,0,0)',
            lakecolor='#1A1D29',
            landcolor='#252836',
            oceancolor='#0E1117',
            showocean=True,
            showlakes=True
        ),
        margin=dict(l=0, r=0, t=10, b=0),
        height=500
    )
    
    st.plotly_chart(fig_map, use_container_width=True)
    
    st.markdown("<hr style='border-color: rgba(108, 99, 255, 0.1); margin: 35px 0;'>", unsafe_allow_html=True)
    
    # Bubble Chart Section
    st.markdown("<h3 style='font-weight: 600;'>The Wealth & Health of Nations (1952 - 2007)</h3>", unsafe_allow_html=True)
    st.markdown("<p style='color: #A0A5C1; font-size: 14px; margin-bottom: 25px;'>Press the **Play** button at the bottom of the chart to watch global development accelerate over 55 years.</p>", unsafe_allow_html=True)
    
    # Bubble Chart
    fig_bubble = px.scatter(
        df_filtered, 
        x="gdpPercap", 
        y="lifeExp", 
        animation_frame="year", 
        animation_group="country",
        size="pop", 
        color="continent", 
        hover_name="country",
        log_x=True, 
        size_max=55, 
        range_x=[100, 100000], 
        range_y=[25, 90],
        labels={
            "gdpPercap": "GDP per Capita (USD, Log Scale)",
            "lifeExp": "Life Expectancy (Years)",
            "pop": "Population",
            "continent": "Continent"
        },
        color_discrete_map={
            "Asia": "#FF6584",
            "Europe": "#6C63FF",
            "Africa": "#FFD166",
            "Americas": "#06D6A0",
            "Oceania": "#118AB2"
        }
    )
    
    fig_bubble.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(26,29,41,0.5)',
        font=dict(color='#FAFAFA'),
        xaxis=dict(
            gridcolor='#252836', 
            zerolinecolor='#252836',
            showgrid=True,
            showline=True,
            linecolor='#252836'
        ),
        yaxis=dict(
            gridcolor='#252836', 
            zerolinecolor='#252836',
            showgrid=True,
            showline=True,
            linecolor='#252836'
        ),
        margin=dict(l=0, r=0, t=10, b=0),
        height=600
    )
    
    # Customize standard plotly play/pause button colors to match style
    fig_bubble.layout.updatemenus[0].buttons[0].args[1]["frame"]["duration"] = 800
    
    st.plotly_chart(fig_bubble, use_container_width=True)

# ------------------------------------------
# TAB 2: COUNTRY COMPARISON DEEP DIVE
# ------------------------------------------
with tab_comparison:
    st.markdown("<h3 style='font-weight: 600; margin-top: 15px;'>Multi-Country Development Trajectories</h3>", unsafe_allow_html=True)
    st.markdown("<p style='color: #A0A5C1; font-size: 14px; margin-bottom: 25px;'>Select and compare country development paths across health, wealth, or population growth side-by-side.</p>", unsafe_allow_html=True)
    
    col_comp_1, col_comp_2, col_comp_3 = st.columns([2, 1, 1])
    
    with col_comp_1:
        unique_countries = sorted(list(df_filtered['country'].unique()))
        selected_countries = st.multiselect(
            "Select Countries to Compare",
            options=unique_countries,
            default=["United States", "China", "India", "Germany", "Japan"],
            help="Select one or more countries to plot comparison lines."
        )
        
    with col_comp_2:
        comp_metric = st.selectbox(
            "Comparison Metric",
            options=["lifeExp", "gdpPercap", "pop"],
            format_func=lambda x: "Life Expectancy" if x == "lifeExp" else "GDP per Capita" if x == "gdpPercap" else "Population",
            key="comp_metric_sel"
        )
        
    with col_comp_3:
        scale_type = st.radio(
            "Y-Axis Scale Type",
            options=["Linear", "Logarithmic"],
            horizontal=True,
            help="Logarithmic scale is recommended when comparing countries with vast population or GDP disparities."
        )

    if not selected_countries:
        st.warning("Please select at least one country to begin visual comparison.")
    else:
        df_comp = df_raw[df_raw['country'].isin(selected_countries)]
        
        fig_comp = px.line(
            df_comp,
            x="year",
            y=comp_metric,
            color="country",
            hover_name="country",
            markers=True,
            labels={
                "year": "Year",
                "lifeExp": "Life Expectancy (Years)",
                "gdpPercap": "GDP per Capita (USD)",
                "pop": "Population",
                "country": "Country"
            },
            color_discrete_sequence=px.colors.qualitative.Bold
        )
        
        fig_comp.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(26,29,41,0.5)',
            font=dict(color='#FAFAFA'),
            xaxis=dict(
                gridcolor='#252836',
                zerolinecolor='#252836',
                tickmode='linear',
                tick0=1952,
                dtick=5,
                showgrid=True
            ),
            yaxis=dict(
                gridcolor='#252836',
                zerolinecolor='#252836',
                type="log" if scale_type == "Logarithmic" else "linear",
                showgrid=True
            ),
            margin=dict(l=0, r=0, t=15, b=0),
            height=500
        )
        
        st.plotly_chart(fig_comp, use_container_width=True)
        
        # Grid layout for country-specific detailed statistics
        st.markdown("<h4 style='margin-top: 30px; font-weight: 600;'>Growth Summary (1952 ➜ 2007)</h4>", unsafe_allow_html=True)
        
        summary_cols = st.columns(min(len(selected_countries), 4))
        for idx, country in enumerate(selected_countries[:4]):
            col_target = summary_cols[idx % 4]
            country_df = df_comp[df_comp['country'] == country].sort_values('year')
            if len(country_df) >= 2:
                val_1952 = country_df.iloc[0][comp_metric]
                val_2007 = country_df.iloc[-1][comp_metric]
                delta_val = val_2007 - val_1952
                pct_val = (delta_val / val_1952) * 100 if val_1952 != 0 else 0
                
                # Format summary metrics nicely
                if comp_metric == "lifeExp":
                    format_str = f"Avg: {val_2007:.1f} Yrs (▲ {delta_val:+.1f} Yrs)"
                elif comp_metric == "gdpPercap":
                    format_str = f"GDP: ${val_2007:,.0f} (▲ {pct_val:+.1f}%)"
                else:
                    format_str = f"Pop: {val_2007/1e6:.1f}M (▲ {pct_val:+.1f}%)"
                    
                with col_target:
                    st.markdown(f"""
                    <div class="metric-card" style="padding: 16px; margin-bottom: 10px; border-color: rgba(255, 101, 132, 0.1);">
                        <div class="metric-label" style="font-size: 12px; margin-bottom: 4px;">{country}</div>
                        <div style="font-size: 15px; font-weight: 600; color: #FAFAFA;">{format_str}</div>
                    </div>
                    """, unsafe_allow_html=True)

# ------------------------------------------
# TAB 3: DETAILED DATASET EXPLORER
# ------------------------------------------
with tab_data:
    st.markdown("<h3 style='font-weight: 600; margin-top: 15px;'>Interactive Database</h3>", unsafe_allow_html=True)
    st.markdown("<p style='color: #A0A5C1; font-size: 14px; margin-bottom: 25px;'>Search, filter, and export the entire Gapminder development database.</p>", unsafe_allow_html=True)
    
    col_f1, col_f2, col_f3 = st.columns([1, 1, 2])
    with col_f1:
        f_year = st.multiselect("Filter by Year", options=available_years, default=[2007])
    with col_f2:
        f_continent = st.multiselect("Filter by Continent", options=all_continents, default=all_continents, key="f_cont")
    with col_f3:
        search_query = st.text_input("🔍 Search Country", placeholder="e.g. Canada, Japan...")

    # Filter dataframe
    df_db = df_raw.copy()
    if f_year:
        df_db = df_db[df_db['year'].isin(f_year)]
    if f_continent:
        df_db = df_db[df_db['continent'].isin(f_continent)]
    if search_query:
        df_db = df_db[df_db['country'].str.contains(search_query, case=False)]
        
    st.markdown("<h5 style='color: #A0A5C1; font-weight: 500;'>Showing {} records</h5>".format(len(df_db)), unsafe_allow_html=True)
    
    # Styled table
    st.dataframe(
        df_db.reset_index(drop=True),
        column_config={
            "country": "Country Name",
            "continent": "Continent",
            "year": "Year",
            "lifeExp": st.column_config.NumberColumn("Life Expectancy (Yrs)", format="%.1f"),
            "gdpPercap": st.column_config.NumberColumn("GDP per Capita", format="$%,.0f"),
            "pop": st.column_config.NumberColumn("Total Population", format="%,d"),
            "iso_alpha": "ISO Code",
            "iso_num": None
        },
        use_container_width=True,
        height=400
    )
    
    # CSV download capability
    csv_data = df_db.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Download Filtered Dataset as CSV",
        data=csv_data,
        file_name="gapminder_filtered_data.csv",
        mime="text/csv",
        help="Download the filtered records currently visible in the database table."
    )
