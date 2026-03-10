from fpdf import FPDF
import datetime

class PDFReport(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(0, 10, 'Microbiology Data Analysis Report', 0, 1, 'C')
        self.set_font('Arial', 'I', 10)
        self.cell(0, 10, f"Generated on {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", 0, 1, 'C')
        self.ln(10)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

def create_text_report(stats, summary, data_type):
    report = []
    report.append("Microbiology Data Analysis Report")
    report.append("=" * 40)
    report.append(f"Date: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report.append(f"Detected Data Type: {data_type.replace('_', ' ').title()}")
    report.append("-" * 40)
    
    report.append("Experiment Summary:")
    report.append(summary.replace("**", "").replace("###", ""))
    report.append("-" * 40)
    
    report.append("Statistical Details:")
    for k, v in stats.items():
        if isinstance(v, (int, float)):
            report.append(f" - {k.replace('_', ' ').capitalize()}: {v:.2f}")
        else:
            report.append(f" - {k.replace('_', ' ').capitalize()}: {v}")
            
    report.append("=" * 40)
    return "\n".join(report)

def create_pdf_report(stats, summary, data_type, output_path="report.pdf"):
    pdf = PDFReport()
    pdf.add_page()
    
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(0, 10, "1. Experiment Summary", 0, 1)
    pdf.set_font("Arial", '', 11)
    
    # Strip markdown from summary
    clean_summary = summary.replace("**", "").replace("###", "").strip()
    pdf.multi_cell(0, 10, clean_summary)
    pdf.ln(5)
    
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(0, 10, "2. Statistical Analysis", 0, 1)
    pdf.set_font("Arial", '', 11)
    
    for k, v in stats.items():
        if isinstance(v, (int, float)):
             pdf.cell(0, 8, f"{k.replace('_', ' ').capitalize()}: {v:.2f}", 0, 1)
        else:
             pdf.cell(0, 8, f"{k.replace('_', ' ').capitalize()}: {v}", 0, 1)
             
    pdf.output(output_path)
    return output_path
