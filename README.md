# Microbiology Data Analysis Tool

This project is a Python-based data analysis tool designed to help students and researchers analyze microbiology experiment data. The tool allows users to upload experimental datasets such as bacterial growth measurements or colony counts and automatically generate statistical analysis and visualizations.

## Features
- **Data Upload**: Upload CSV or Excel files containing your experiment data.
- **Data Cleaning**: Automatically handles missing values.
- **Auto Data Detection**: The tool detects whether the data is a growth curve, colony count, or antibiotic comparison analysis.
- **Statistical Analysis**: Calculates basic statistics like growth rate, mean, standard deviation, and maximum/minimum values.
- **Visualizations**: Interactive line curves and bar charts visualizing bacterial growth and colony distribution.
- **Report Generation**: Automatically generates downloadabe TXT and PDF experiment summaries.

## Getting Started

1. **Install Dependencies**
   It's recommended to create a virtual environment first. Then, install the required libraries:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Application**
   ```bash
   streamlit run app.py
   ```

3. **Sample Data**
   You can find sample datasets inside the `data/` folder to test the functionalities.
   - `sample_dataset.csv` - Bacterial Growth Curve data
   - `sample_colony_data.csv` - Plate Colony Count data
   - `sample_antibiotic.csv` - Antibiotic vs Control data
