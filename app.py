import streamlit as st
import pandas as pd
import os
import io
from analysis import load_data, clean_data, detect_data_type, calculate_statistics, generate_summary
from visualization import plot_growth_curve, plot_colony_counts, plot_distribution, plot_antibiotic_comparison
from report_generator import create_text_report, create_pdf_report

st.set_page_config(page_title="Microbiology Data Analysis", layout="wide", page_icon="🧫")

st.title("🧫 Microbiology Data Analysis Tool")
st.markdown("""
Welcome to the Microbiology Data Analysis tool. Upload your experimental data 
(e.g., bacterial growth, colony counts) to automatically generate statistical analysis and visualizations.
""")

st.sidebar.header("Data Upload")
uploaded_file = st.sidebar.file_uploader("Upload your dataset (CSV or Excel)", type=['csv', 'xlsx', 'xls'])

st.sidebar.markdown("""
### Sample Data Formats
**Growth Curve:**
- `Time (hours)`, `Bacteria Count`

**Colony Count:**
- `Plate`, `Colony Count`

**Antibiotic Comparison:**
- `Time (hours)`, `Control Bacteria Count`, `Antibiotic Bacteria Count`
""")

if uploaded_file is not None:
    # 1. Load Data
    df, error = load_data(uploaded_file)
    
    if error:
        st.error(f"Error loading file: {error}")
    else:
        st.success("File uploaded successfully!")
        
        # 2. Clean Data
        df_clean, rows_dropped = clean_data(df)
        if rows_dropped > 0:
            st.warning(f"Removed {rows_dropped} rows containing missing/empty values during cleanup.")
            
        with st.expander("View Raw Data"):
            st.dataframe(df)
            
        with st.expander("View Cleaned Data", expanded=True):
            st.dataframe(df_clean)
            
        # 3. Detect Data Type
        data_type = detect_data_type(df_clean)
        
        st.subheader("Data Analysis")
        st.info(f"Detected Dataset Type: **{data_type.replace('_', ' ').title()}**")
        
        if data_type != 'unknown':
            # 4. Calculate Statistics
            stats = calculate_statistics(df_clean, data_type)
            
            # Display Key Metrics
            col1, col2, col3, col4 = st.columns(4)
            if data_type == 'growth_curve':
                col1.metric("Initial Count", f"{stats['initial_count']:.1f}")
                col2.metric("Final Count", f"{stats['final_count']:.1f}")
                col3.metric("Growth Rate", f"{stats['growth_rate']:.2f}")
                if stats['growth_factor']:
                    col4.metric("Growth Factor", f"{stats['growth_factor']:.2f}x")
                    
            elif data_type == 'colony_count':
                col1.metric("Mean Count", f"{stats['mean']:.1f}")
                col2.metric("Max Count", f"{stats['max']}")
                col3.metric("Min Count", f"{stats['min']}")
                col4.metric("Std Deviation", f"{stats['std']:.2f}")
                
            elif data_type == 'antibiotic_comparison':
                col1.metric("Control Final", f"{stats['final_control']:.1f}")
                col2.metric("Antibiotic Final", f"{stats['final_anti']:.1f}")
                col3.metric("Reduction (%)", f"{stats['reduction_pct']:.2f}%")
                col4.metric("Control Mean", f"{stats['control_mean']:.1f}")
            
            st.markdown("---")
            
            # 5. Visualizations
            st.subheader("Visualizations")
            col_v1, col_v2 = st.columns(2)
            
            with col_v1:
                if data_type == 'growth_curve':
                    fig1 = plot_growth_curve(df_clean, stats['time_col'], stats['count_col'])
                    st.pyplot(fig1)
                elif data_type == 'colony_count':
                    fig1 = plot_colony_counts(df_clean, stats['plate_col'], stats['count_col'])
                    st.pyplot(fig1)
                elif data_type == 'antibiotic_comparison':
                    fig1 = plot_antibiotic_comparison(df_clean, stats['time_col'], stats['control_col'], stats['anti_col'])
                    st.pyplot(fig1)
            
            with col_v2:
                if data_type in ['growth_curve', 'colony_count']:
                    fig2 = plot_distribution(df_clean, stats['count_col'])
                    st.pyplot(fig2)
                elif data_type == 'antibiotic_comparison':
                     st.markdown("Distribution plot is not typically used for this multi-column comparison.")
                     
            st.markdown("---")
            
            # 6. Experiment Summary
            st.subheader("Experiment Summary")
            summary_text = generate_summary(stats, data_type)
            st.markdown(summary_text)
            
            st.markdown("---")
            
            # 7. Report Generation
            st.subheader("Generate Report")
            text_report = create_text_report(stats, summary_text, data_type)
            
            col_dl1, col_dl2 = st.columns(2)
            with col_dl1:
                 st.download_button(
                     label="Download Text Report",
                     data=text_report,
                     file_name="microbiology_report.txt",
                     mime="text/plain"
                 )
                 
            with col_dl2:
                 pdf_temp_path = "temp_report.pdf"
                 create_pdf_report(stats, summary_text, data_type, output_path=pdf_temp_path)
                 with open(pdf_temp_path, "rb") as pdf_file:
                     PDFbyte = pdf_file.read()
                 st.download_button(
                     label="Download PDF Report",
                     data=PDFbyte,
                     file_name="microbiology_report.pdf",
                     mime="application/octet-stream"
                 )
                 
        else:
            st.warning("Could not automatically detect data format. Ensure columns use expected names (e.g., 'Time', 'Bacteria Count', 'Plate', 'Colony Count').")
else:
    st.info("Please upload a file to get started.")
