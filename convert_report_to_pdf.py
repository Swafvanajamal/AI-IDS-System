"""
Convert Markdown Report to PDF
This script converts the IDS coursework report from Markdown to PDF format
"""

try:
    from markdown2 import markdown
    from weasyprint import HTML, CSS
    import os
    
    print("Converting IDS Coursework Report to PDF...")
    
    # Read the markdown file
    with open('IDS_Coursework_Report.md', 'r', encoding='utf-8') as f:
        md_content = f.read()
    
    # Convert markdown to HTML
    html_content = markdown(md_content, extras=['tables', 'fenced-code-blocks', 'header-ids'])
    
    # Create a complete HTML document with styling
    full_html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <style>
            @page {{
                size: A4;
                margin: 2.5cm;
            }}
            body {{
                font-family: 'Georgia', 'Times New Roman', serif;
                line-height: 1.6;
                color: #333;
                max-width: 800px;
                margin: 0 auto;
            }}
            h1 {{
                color: #1a1a1a;
                border-bottom: 3px solid #0066cc;
                padding-bottom: 10px;
                margin-top: 30px;
                font-size: 28px;
            }}
            h2 {{
                color: #0066cc;
                margin-top: 25px;
                font-size: 22px;
                border-bottom: 2px solid #ccc;
                padding-bottom: 5px;
            }}
            h3 {{
                color: #0066cc;
                margin-top: 20px;
                font-size: 18px;
            }}
            h4 {{
                color: #333;
                margin-top: 15px;
                font-size: 16px;
            }}
            table {{
                border-collapse: collapse;
                width: 100%;
                margin: 20px 0;
                font-size: 14px;
            }}
            th, td {{
                border: 1px solid #ddd;
                padding: 12px;
                text-align: left;
            }}
            th {{
                background-color: #0066cc;
                color: white;
                font-weight: bold;
            }}
            tr:nth-child(even) {{
                background-color: #f9f9f9;
            }}
            code {{
                background-color: #f4f4f4;
                padding: 2px 6px;
                border-radius: 3px;
                font-family: 'Courier New', monospace;
                font-size: 13px;
            }}
            pre {{
                background-color: #f4f4f4;
                padding: 15px;
                border-radius: 5px;
                border-left: 4px solid #0066cc;
                overflow-x: auto;
            }}
            pre code {{
                background-color: transparent;
                padding: 0;
            }}
            img {{
                max-width: 100%;
                height: auto;
                display: block;
                margin: 20px auto;
                border: 1px solid #ddd;
                border-radius: 5px;
                padding: 5px;
            }}
            blockquote {{
                border-left: 4px solid #0066cc;
                padding-left: 20px;
                margin-left: 0;
                color: #666;
                font-style: italic;
            }}
            ul, ol {{
                margin: 15px 0;
                padding-left: 30px;
            }}
            li {{
                margin: 8px 0;
            }}
            strong {{
                color: #0066cc;
            }}
            .page-break {{
                page-break-after: always;
            }}
        </style>
    </head>
    <body>
        {html_content}
    </body>
    </html>
    """
    
    # Convert HTML to PDF
    HTML(string=full_html).write_pdf('IDS_Coursework_Report.pdf')
    
    print("✓ Successfully converted to PDF!")
    print("  Output file: IDS_Coursework_Report.pdf")
    
except ImportError as e:
    print("❌ Required libraries not installed.")
    print("\nPlease install the required packages:")
    print("  pip3 install markdown2 weasyprint")
    print("\nNote: WeasyPrint may require additional system dependencies.")
    print("On macOS, you may need to install:")
    print("  brew install pango")
    print("\nAlternatively, you can:")
    print("1. Open IDS_Coursework_Report.md in any markdown viewer")
    print("2. Export/Print to PDF from your viewer")
    print("3. Or use online converters like markdown-pdf.com")
    
except Exception as e:
    print(f"❌ Error during conversion: {e}")
    print("\nAlternative methods to create PDF:")
    print("1. Use VS Code with 'Markdown PDF' extension")
    print("2. Use online converter: https://www.markdowntopdf.com/")
    print("3. Open in Typora and export to PDF")
    print("4. Use pandoc: pandoc IDS_Coursework_Report.md -o IDS_Coursework_Report.pdf")
