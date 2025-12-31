"""
Data export utilities for M6r Portfolio
Export to CSV, Excel, JSON, PDF
"""
import csv
import json
from io import StringIO, BytesIO
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


class ExportManager:
    """Manage data exports in various formats"""
    
    @staticmethod
    def to_csv(data, fields=None):
        """
        Export data to CSV
        
        Args:
            data: List of dictionaries
            fields: List of fields to export (None = all)
        
        Returns:
            CSV string
        """
        if not data:
            return ""
        
        output = StringIO()
        
        # Determine fields
        if not fields:
            fields = list(data[0].keys())
        
        # Write CSV
        writer = csv.DictWriter(output, fieldnames=fields)
        writer.writeheader()
        
        for row in data:
            writer.writerow({k: row.get(k, '') for k in fields})
        
        return output.getvalue()
    
    @staticmethod
    def to_json(data, pretty=True):
        """
        Export data to JSON
        
        Args:
            data: Data to export
            pretty: Pretty print JSON
        
        Returns:
            JSON string
        """
        if pretty:
            return json.dumps(data, indent=2, ensure_ascii=False, default=str)
        return json.dumps(data, ensure_ascii=False, default=str)
    
    @staticmethod
    def to_excel(data, sheet_name='Data'):
        """
        Export data to Excel (requires openpyxl)
        
        Args:
            data: List of dictionaries
            sheet_name: Name of Excel sheet
        
        Returns:
            Excel file bytes
        """
        try:
            from openpyxl import Workbook
            from openpyxl.styles import Font, PatternFill
            
            wb = Workbook()
            ws = wb.active
            ws.title = sheet_name
            
            if not data:
                return None
            
            # Headers
            headers = list(data[0].keys())
            ws.append(headers)
            
            # Style headers
            header_fill = PatternFill(
                start_color="00FF41",
                end_color="00FF41",
                fill_type="solid"
            )
            header_font = Font(bold=True)
            
            for cell in ws[1]:
                cell.fill = header_fill
                cell.font = header_font
            
            # Data rows
            for row in data:
                ws.append([row.get(h, '') for h in headers])
            
            # Auto-size columns
            for column in ws.columns:
                max_length = 0
                column_letter = column[0].column_letter
                for cell in column:
                    try:
                        if len(str(cell.value)) > max_length:
                            max_length = len(cell.value)
                    except:
                        pass
                adjusted_width = min(max_length + 2, 50)
                ws.column_dimensions[column_letter].width = adjusted_width
            
            # Save to bytes
            output = BytesIO()
            wb.save(output)
            output.seek(0)
            
            return output.getvalue()
            
        except ImportError:
            logger.error("openpyxl not installed")
            return None
    
    @staticmethod
    def to_xml(data, root_tag='data', item_tag='item'):
        """
        Export data to XML
        
        Args:
            data: List of dictionaries
            root_tag: Root element tag
            item_tag: Item element tag
        
        Returns:
            XML string
        """
        xml = f'<?xml version="1.0" encoding="UTF-8"?>\n<{root_tag}>\n'
        
        for item in data:
            xml += f'  <{item_tag}>\n'
            for key, value in item.items():
                # Escape XML special characters
                value = str(value).replace('&', '&amp;')
                value = value.replace('<', '&lt;')
                value = value.replace('>', '&gt;')
                xml += f'    <{key}>{value}</{key}>\n'
            xml += f'  </{item_tag}>\n'
        
        xml += f'</{root_tag}>'
        return xml
    
    @staticmethod
    def to_html_table(data, title=None, style='default'):
        """
        Export data as HTML table
        
        Args:
            data: List of dictionaries
            title: Table title
            style: CSS style ('default', 'minimal', 'dark')
        
        Returns:
            HTML string
        """
        styles = {
            'default': '''
                <style>
                    table { border-collapse: collapse; width: 100%; }
                    th { background: #00ff41; color: #000; padding: 10px; }
                    td { border: 1px solid #ddd; padding: 8px; }
                    tr:nth-child(even) { background: #f2f2f2; }
                </style>
            ''',
            'minimal': '''
                <style>
                    table { border-collapse: collapse; }
                    th, td { padding: 8px; text-align: left; }
                    th { border-bottom: 2px solid #333; }
                </style>
            ''',
            'dark': '''
                <style>
                    table { border-collapse: collapse; background: #000; }
                    th { background: #00ff41; color: #000; padding: 10px; }
                    td { color: #00ff41; border: 1px solid #333; padding: 8px; }
                </style>
            '''
        }
        
        html = f'<!DOCTYPE html><html><head>{styles.get(style, styles["default"])}</head><body>'
        
        if title:
            html += f'<h2>{title}</h2>'
        
        if not data:
            return html + '<p>No data</p></body></html>'
        
        html += '<table>'
        
        # Headers
        html += '<tr>'
        for key in data[0].keys():
            html += f'<th>{key}</th>'
        html += '</tr>'
        
        # Rows
        for row in data:
            html += '<tr>'
            for value in row.values():
                html += f'<td>{value}</td>'
            html += '</tr>'
        
        html += '</table></body></html>'
        return html
    
    @staticmethod
    def to_markdown(data, title=None):
        """
        Export data as Markdown table
        
        Args:
            data: List of dictionaries
            title: Table title
        
        Returns:
            Markdown string
        """
        if not data:
            return "No data"
        
        md = ""
        
        if title:
            md += f"# {title}\n\n"
        
        # Headers
        headers = list(data[0].keys())
        md += "| " + " | ".join(headers) + " |\n"
        md += "| " + " | ".join(["---"] * len(headers)) + " |\n"
        
        # Rows
        for row in data:
            md += "| " + " | ".join([str(row.get(h, '')) for h in headers]) + " |\n"
        
        return md


class ReportGenerator:
    """Generate comprehensive reports"""
    
    @staticmethod
    def generate_summary_report(data_dict, title="Portfolio Summary"):
        """
        Generate HTML summary report
        
        Args:
            data_dict: Dictionary of data types and their data
            title: Report title
        
        Returns:
            HTML string
        """
        html = f'''
        <!DOCTYPE html>
        <html>
        <head>
            <title>{title}</title>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 20px; }}
                h1 {{ color: #00ff41; }}
                h2 {{ color: #333; border-bottom: 2px solid #00ff41; }}
                .stat {{ display: inline-block; margin: 10px; padding: 15px;
                        background: #f0f0f0; border-left: 4px solid #00ff41; }}
                .stat-value {{ font-size: 24px; font-weight: bold; }}
                .stat-label {{ color: #666; }}
                table {{ border-collapse: collapse; width: 100%; margin: 20px 0; }}
                th {{ background: #00ff41; padding: 10px; }}
                td {{ border: 1px solid #ddd; padding: 8px; }}
                .footer {{ margin-top: 30px; color: #666; font-size: 12px; }}
            </style>
        </head>
        <body>
            <h1>{title}</h1>
            <p>Generated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}</p>
        '''
        
        # Statistics
        html += '<h2>Statistics</h2><div>'
        for data_type, data in data_dict.items():
            count = len(data) if isinstance(data, list) else 0
            html += f'''
            <div class="stat">
                <div class="stat-value">{count}</div>
                <div class="stat-label">{data_type.title()}</div>
            </div>
            '''
        html += '</div>'
        
        # Data tables
        for data_type, data in data_dict.items():
            if isinstance(data, list) and data:
                html += f'<h2>{data_type.title()}</h2>'
                html += ExportManager.to_html_table(data[:10], style='minimal')
                if len(data) > 10:
                    html += f'<p><em>Showing 10 of {len(data)} items</em></p>'
        
        html += '''
            <div class="footer">
                <p>M6r Portfolio - Automated Report</p>
            </div>
        </body>
        </html>
        '''
        
        return html
    
    @staticmethod
    def generate_analytics_report(contacts, newsletter, projects):
        """Generate analytics report"""
        html = '''
        <!DOCTYPE html>
        <html>
        <head>
            <title>Analytics Report</title>
            <style>
                body { font-family: Arial; margin: 20px; }
                .metric { background: #f0f0f0; padding: 20px; margin: 10px;
                         border-radius: 5px; }
                .metric-value { font-size: 36px; color: #00ff41; }
            </style>
        </head>
        <body>
            <h1>Analytics Report</h1>
        '''
        
        # Metrics
        html += f'''
        <div class="metric">
            <div class="metric-value">{len(contacts)}</div>
            <div>Total Contacts</div>
        </div>
        <div class="metric">
            <div class="metric-value">{len(newsletter)}</div>
            <div>Newsletter Subscribers</div>
        </div>
        <div class="metric">
            <div class="metric-value">{len(projects)}</div>
            <div>Total Projects</div>
        </div>
        '''
        
        html += '</body></html>'
        return html
