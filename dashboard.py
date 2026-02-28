import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime

# Page configuration
st.set_page_config(page_title="CO2 Dashboard", layout="wide")

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv('data.csv')
    df['Date'] = pd.to_datetime(df['Date'])
    return df

df = load_data()

# Title
st.title("📊 Dashboard การดูดซับ CO2 และคุณภาพสิ่งแวดล้อม")
st.markdown("---")

# Key Metrics
col1, col2, col3, col4 = st.columns(4)

with col1:
    avg_co2 = df['ปริมาณการดูดซับ CO2 (ตัน)'].mean()
    st.metric("๏ ปริมาณ CO2 เฉลี่ย", f"{avg_co2:,.0f} ตัน")

with col2:
    max_co2 = df['ปริมาณการดูดซับ CO2 (ตัน)'].max()
    st.metric("๏ ปริมาณ CO2 สูงสุด", f"{max_co2:,.0f} ตัน")

with col3:
    avg_area = df['พื้นที่คุณภาพ (km²)'].mean()
    st.metric("๏ พื้นที่เฉลี่ย", f"{avg_area:.2f} km²")

with col4:
    avg_weight = df['พยุง (ดำ)'].mean()
    st.metric("๏ พยุง เฉลี่ย", f"{avg_weight:.0f}")

st.markdown("---")

# Tab selection
tab1, tab2, tab3, tab4 = st.tabs(["📈 แนวโน้ม", "📊 เปรียบเทียบ", "🔍 รายละเอียด", "📋 ข้อมูล"])

with tab1:
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("แนวโน้มปริมาณการดูดซับ CO2")
        fig1 = px.line(df, x='Date', y='ปริมาณการดูดซับ CO2 (ตัน)', 
                       title="CO2 Absorption Over Time",
                       markers=True, labels={'ปริมาณการดูดซับ CO2 (ตัน)': 'ปริมาณ CO2 (ตัน)'})
        fig1.update_layout(hovermode='x unified', xaxis_title='วันที่', yaxis_title='ปริมาณ (ตัน)')
        st.plotly_chart(fig1, use_container_width=True)
    
    with col2:
        st.subheader("แนวโน้มพื้นที่คุณภาพ")
        fig2 = px.line(df, x='Date', y='พื้นที่คุณภาพ (km²)',
                       title="Quality Area Over Time",
                       markers=True, labels={'พื้นที่คุณภาพ (km²)': 'พื้นที่ (km²)'})
        fig2.update_layout(hovermode='x unified', xaxis_title='วันที่', yaxis_title='พื้นที่ (km²)')
        st.plotly_chart(fig2, use_container_width=True)

with tab2:
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("CO2 vs ปริมาณสารเคมี")
        fig3 = go.Figure()
        fig3.add_trace(go.Scatter(x=df['Date'], y=df['ปริมาณการดูดซับ CO2 (ตัน)'],
                                  mode='lines', name='CO2 (ตัน)', yaxis='y'))
        fig3.add_trace(go.Scatter(x=df['Date'], y=df['พยุง (ดำ)'],
                                  mode='lines', name='พยุง (ดำ)', yaxis='y2'))
        fig3.update_layout(
            title="เปรียบเทียบ CO2 และ พยุง",
            xaxis_title='วันที่',
            yaxis=dict(title='ปริมาณ CO2 (ตัน)'),
            yaxis2=dict(title='พยุง (ดำ)', overlaying='y', side='right'),
            hovermode='x unified'
        )
        st.plotly_chart(fig3, use_container_width=True)
    
    with col2:
        st.subheader("CO2 vs พื้นที่คุณภาพ")
        fig4 = go.Figure()
        fig4.add_trace(go.Scatter(x=df['Date'], y=df['ปริมาณการดูดซับ CO2 (ตัน)'],
                                  mode='lines', name='CO2 (ตัน)', yaxis='y'))
        fig4.add_trace(go.Scatter(x=df['Date'], y=df['พื้นที่คุณภาพ (km²)'],
                                  mode='lines', name='พื้นที่ (km²)', yaxis='y2'))
        fig4.update_layout(
            title="เปรียบเทียบ CO2 และ พื้นที่",
            xaxis_title='วันที่',
            yaxis=dict(title='ปริมาณ CO2 (ตัน)'),
            yaxis2=dict(title='พื้นที่ (km²)', overlaying='y', side='right'),
            hovermode='x unified'
        )
        st.plotly_chart(fig4, use_container_width=True)

with tab3:
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("การกระจายปริมาณ CO2")
        fig5 = px.histogram(df, x='ปริมาณการดูดซับ CO2 (ตัน)', nbins=20,
                           title="Distribution of CO2 Absorption")
        st.plotly_chart(fig5, use_container_width=True)
    
    with col2:
        st.subheader("สถิติตามปีก.พ.")
        yearly_stats = df.copy()
        yearly_stats['Year'] = yearly_stats['Date'].dt.year
        year_summary = yearly_stats.groupby('Year').agg({
            'ปริมาณการดูดซับ CO2 (ตัน)': ['mean', 'min', 'max'],
            'พื้นที่คุณภาพ (km²)': 'mean',
            'พยุง (ดำ)': 'mean'
        }).round(2)
        st.dataframe(year_summary, use_container_width=True)

with tab4:
    st.subheader("ข้อมูลเชิงลึก")
    
    # Detailed statistics
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.write("**สถิติปริมาณ CO2 (ตัน)**")
        co2_stats = df['ปริมาณการดูดซับ CO2 (ตัน)'].describe().round(2)
        st.write(co2_stats)
    
    with col2:
        st.write("**สถิติพื้นที่ (km²)**")
        area_stats = df['พื้นที่คุณภาพ (km²)'].describe().round(2)
        st.write(area_stats)
    
    with col3:
        st.write("**สถิติพยุง (ดำ)**")
        weight_stats = df['พยุง (ดำ)'].describe().round(2)
        st.write(weight_stats)
    
    st.markdown("---")
    st.subheader("ตารางข้อมูลสมบูรณ์")
    
    # Display full data table with some formatting
    display_df = df.copy()
    display_df['Date'] = display_df['Date'].dt.strftime('%Y-%m-%d')
    st.dataframe(display_df, use_container_width=True)
    
    # Download button
    csv = display_df.to_csv(index=False)
    st.download_button(
        label="📥 ดาวน์โหลด CSV",
        data=csv,
        file_name="co2_dashboard_data.csv",
        mime="text/csv"
    )
