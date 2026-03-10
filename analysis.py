import pandas as pd
import numpy as np

def load_data(uploaded_file):
    """Loads CSV or Excel data into a pandas DataFrame."""
    try:
        if uploaded_file.name.endswith('.csv'):
            df = pd.read_csv(uploaded_file)
        elif uploaded_file.name.endswith(('.xls', '.xlsx')):
            df = pd.read_excel(uploaded_file)
        else:
            return None, "Unsupported file format."
        return df, None
    except Exception as e:
        return None, str(e)

def clean_data(df):
    """Removes rows with missing values and returns cleaned dataframe."""
    initial_rows = len(df)
    df_clean = df.dropna()
    rows_dropped = initial_rows - len(df_clean)
    
    # Optional: ensure columns are numeric where possible (excluding labels)
    for col in df_clean.columns:
        # Try converting to numeric, if fail, keep as string/object
        df_clean[col] = pd.to_numeric(df_clean[col], errors='ignore')
        
    return df_clean, rows_dropped

def detect_data_type(df):
    """
    Detects whether the data is a growth curve, colony count, or antibiotic comparison.
    Returns: 'growth_curve', 'colony_count', 'antibiotic_comparison', or 'unknown'
    """
    cols = [c.lower() for c in df.columns]
    
    if any('antibiotic' in c for c in cols) and any('control' in c for c in cols):
        return 'antibiotic_comparison'
    elif any('plate' in c for c in cols) or any('colony' in c for c in cols):
        return 'colony_count'
    elif any('time' in c for c in cols) and (any('bacteria' in c for c in cols) or any('count' in c for c in cols)):
        return 'growth_curve'
    
    # Fallback heuristic
    if len(cols) == 2:
        if df[df.columns[1]].dtype in [np.float64, np.int64]:
             if df[df.columns[0]].dtype in [np.float64, np.int64]:
                 return 'growth_curve' # Both numeric
             else:
                 return 'colony_count' # Categorical and numeric
    return 'unknown'

def calculate_statistics(df, data_type):
    """Calculates basic statistics based on data type."""
    stats = {}
    if data_type == 'growth_curve' and len(df.columns) >= 2:
        time_col = df.columns[0]
        count_col = df.columns[1]
        
        stats['mean'] = df[count_col].mean()
        stats['max'] = df[count_col].max()
        stats['min'] = df[count_col].min()
        stats['std'] = df[count_col].std()
        
        initial_val = df[count_col].iloc[0]
        final_val = df[count_col].iloc[-1]
        total_time = df[time_col].iloc[-1] - df[time_col].iloc[0]
        
        if total_time > 0:
            stats['growth_rate'] = (final_val - initial_val) / total_time
        else:
            stats['growth_rate'] = 0
            
        if initial_val > 0:
            stats['growth_factor'] = final_val / initial_val
        else:
            stats['growth_factor'] = None
            
        stats['initial_count'] = initial_val
        stats['final_count'] = final_val
        stats['time_col'] = time_col
        stats['count_col'] = count_col

    elif data_type == 'colony_count' and len(df.columns) >= 2:
        plate_col = df.columns[0]
        count_col = df.columns[1]
        
        stats['mean'] = df[count_col].mean()
        stats['max'] = df[count_col].max()
        stats['min'] = df[count_col].min()
        stats['std'] = df[count_col].std()
        stats['plate_col'] = plate_col
        stats['count_col'] = count_col

    elif data_type == 'antibiotic_comparison' and len(df.columns) >= 3:
        time_col = df.columns[0]
        control_col = df.columns[1]
        anti_col = df.columns[2]
        
        stats['control_mean'] = df[control_col].mean()
        stats['anti_mean'] = df[anti_col].mean()
        stats['control_max'] = df[control_col].max()
        stats['anti_max'] = df[anti_col].max()
        stats['control_std'] = df[control_col].std()
        stats['anti_std'] = df[anti_col].std()
        
        stats['final_control'] = df[control_col].iloc[-1]
        stats['final_anti'] = df[anti_col].iloc[-1]
        
        if stats['final_control'] > 0:
            stats['reduction_pct'] = ((stats['final_control'] - stats['final_anti']) / stats['final_control']) * 100
        else:
            stats['reduction_pct'] = 0
            
        stats['time_col'] = time_col
        stats['control_col'] = control_col
        stats['anti_col'] = anti_col

    return stats

def generate_summary(stats, data_type):
    """Generates a simple text summary of the experiment."""
    summary = []
    
    if data_type == 'growth_curve':
        summary.append("### Bacterial Growth Experiment Summary")
        summary.append(f"The experiment started with an initial bacterial count of **{stats['initial_count']:.2f}**.")
        summary.append(f"Over the course of the experiment, the count reached a final value of **{stats['final_count']:.2f}**.")
        
        if stats['growth_factor'] is not None:
            summary.append(f"This represents a growth factor of **{stats['growth_factor']:.2f}x** from start to finish.")
            
        summary.append(f"The average growth rate was **{stats.get('growth_rate', 0):.2f}** units per time interval.")
        summary.append(f"The overall mean bacterial count observed was **{stats['mean']:.2f}** with a standard deviation of **{stats['std']:.2f}**.")

    elif data_type == 'colony_count':
        summary.append("### Colony Count Experiment Summary")
        summary.append(f"The analysis calculated an average of **{stats['mean']:.2f}** colonies per plate.")
        summary.append(f"The minimum colony count was **{stats['min']}**, and the highest was **{stats['max']}**.")
        summary.append(f"The standard deviation between the plates is **{stats['std']:.2f}**, which represents the variation in colony formation.")

    elif data_type == 'antibiotic_comparison':
        summary.append("### Antibiotic Effect Comparison Summary")
        summary.append(f"The experiment compared a control group against an antibiotic-treated group.")
        summary.append(f"The final bacterial count in the control group was **{stats['final_control']:.2f}**, while the treated group resulted in **{stats['final_anti']:.2f}**.")
        summary.append(f"This indicates a **{stats['reduction_pct']:.2f}%** reduction in bacterial growth due to the application of the antibiotic.")
        summary.append(f"Overall, the control group maintained an average count of **{stats['control_mean']:.2f}**, compared to **{stats['anti_mean']:.2f}** for the antibiotic group.")

    else:
        summary.append("No standard summary could be generated for this data type.")
        
    return "\n\n".join(summary)
