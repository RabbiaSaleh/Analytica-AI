from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, PageBreak, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from datetime import datetime
import os
from utils.logger import Logger
from utils.helpers import ensure_dir

class PDFReportGenerator:
    """Generate professional PDF reports"""
    
    def __init__(self, output_dir="output/reports"):
        self.output_dir = ensure_dir(output_dir)
        self.logger = Logger()
        self.styles = getSampleStyleSheet()
        self._setup_custom_styles()
    
    def _setup_custom_styles(self):
        """Setup custom paragraph styles"""
        self.styles.add(ParagraphStyle(
            name='CustomTitle',
            parent=self.styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#2c3e50'),
            spaceAfter=30,
            alignment=TA_CENTER
        ))
        
        self.styles.add(ParagraphStyle(
            name='CustomHeading',
            parent=self.styles['Heading2'],
            fontSize=16,
            textColor=colors.HexColor('#34495e'),
            spaceAfter=12,
            spaceBefore=12
        ))
    
    def generate_report(self, analysis_results, graph_paths, filename=None):
        """Generate complete PDF report"""
        if filename is None:
            filename = f"AgentPro_Report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        
        filepath = os.path.join(self.output_dir, filename)
        
        self.logger.info(f"Generating PDF report: {filepath}")
        
        doc = SimpleDocTemplate(filepath, pagesize=letter)
        story = []
        
        story.extend(self._create_cover_page())
        story.append(PageBreak())
        
        story.extend(self._create_summary_section(analysis_results))
        story.append(PageBreak())
        
        story.extend(self._create_statistics_section(analysis_results))
        story.append(PageBreak())
        
        story.extend(self._create_graphs_section(graph_paths))
        story.append(PageBreak())
        
        story.extend(self._create_insights_section())
        
        doc.build(story)
        
        self.logger.info("PDF report generated successfully")
        return filepath
    
    def _create_cover_page(self):
        """Create cover page"""
        elements = []
        
        elements.append(Spacer(1, 2*inch))
        
        title = Paragraph("AgentPro Analysis Report", self.styles['CustomTitle'])
        elements.append(title)
        elements.append(Spacer(1, 0.3*inch))
        
        subtitle = Paragraph(
            f"Generated on {datetime.now().strftime('%B %d, %Y at %H:%M')}",
            self.styles['Normal']
        )
        elements.append(subtitle)
        elements.append(Spacer(1, 0.5*inch))
        
        elements.append(Paragraph(
            "Professional Data Analysis & Insights",
            self.styles['Heading2']
        ))
        
        return elements
    
    def _create_summary_section(self, results):
        """Create summary section"""
        elements = []
        
        elements.append(Paragraph("Executive Summary", self.styles['CustomHeading']))
        elements.append(Spacer(1, 0.2*inch))
        
        if 'basic_info' in results:
            info = results['basic_info']
            summary_text = f"""
            <b>Dataset Overview:</b><br/>
            - Total Rows: {info.get('rows', 'N/A')}<br/>
            - Total Columns: {info.get('columns', 'N/A')}<br/>
            - Memory Usage: {info.get('memory_usage', 0):.2f} MB<br/>
            """
            elements.append(Paragraph(summary_text, self.styles['Normal']))
        
        elements.append(Spacer(1, 0.3*inch))
        
        return elements
    
    def _create_statistics_section(self, results):
        """Create statistics section"""
        elements = []
        
        elements.append(Paragraph("Statistical Analysis", self.styles['CustomHeading']))
        elements.append(Spacer(1, 0.2*inch))
        
        if 'statistics' in results and results['statistics']:
            for col, stats in list(results['statistics'].items())[:5]:
                table_data = [
                    ['Metric', 'Value'],
                    ['Mean', f"{stats.get('mean', 0):.2f}"],
                    ['Median', f"{stats.get('median', 0):.2f}"],
                    ['Std Dev', f"{stats.get('std', 0):.2f}"],
                    ['Min', f"{stats.get('min', 0):.2f}"],
                    ['Max', f"{stats.get('max', 0):.2f}"]
                ]
                
                elements.append(Paragraph(f"<b>{col}</b>", self.styles['Normal']))
                
                table = Table(table_data, colWidths=[2*inch, 2*inch])
                table.setStyle(TableStyle([
                    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#34495e')),
                    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                    ('FONTSIZE', (0, 0), (-1, 0), 12),
                    ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                    ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                    ('GRID', (0, 0), (-1, -1), 1, colors.black)
                ]))
                
                elements.append(table)
                elements.append(Spacer(1, 0.3*inch))
        
        return elements
    
    def _create_graphs_section(self, graph_paths):
        """Create graphs section"""
        elements = []
        
        elements.append(Paragraph("Visual Analysis", self.styles['CustomHeading']))
        elements.append(Spacer(1, 0.2*inch))
        
        if not graph_paths:
            elements.append(Paragraph(
                "No numeric data available for visualization.",
                self.styles['Normal']
            ))
        else:
            graphs_added = 0
            for graph_path in graph_paths[:6]:
                if os.path.exists(graph_path):
                    try:
                        img = Image(graph_path, width=5*inch, height=3.5*inch)
                        elements.append(img)
                        elements.append(Spacer(1, 0.2*inch))
                        graphs_added += 1
                    except Exception as e:
                        self.logger.error(f"Error adding graph: {str(e)}")
            
            if graphs_added == 0:
                elements.append(Paragraph(
                    "Graphs could not be loaded.",
                    self.styles['Normal']
                ))
        
        return elements
    
    def _create_insights_section(self):
        """Create AI insights section (placeholder for future AI integration)"""
        elements = []
        
        elements.append(Paragraph("AI Insights & Recommendations", self.styles['CustomHeading']))
        elements.append(Spacer(1, 0.2*inch))
        
        placeholder_text = """
        <b>[AI Insights Section - To be completed in PyCharm]</b><br/><br/>
        This section is reserved for AI-generated insights using local LLM integration.<br/>
        After deploying the local Phi-3-mini model, this section will automatically populate with:<br/>
        - Pattern recognition and data trends<br/>
        - Anomaly explanations and business impact<br/>
        - Strategic recommendations<br/>
        - Predictive insights<br/>
        """
        
        elements.append(Paragraph(placeholder_text, self.styles['Normal']))
        
        return elements
