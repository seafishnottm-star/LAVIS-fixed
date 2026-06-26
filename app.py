from flask import Flask
import markdown

app = Flask(__name__)

@app.route('/')
def home():
    try:
        with open('README.md', 'r', encoding='utf-8') as f:
            readme_content = f.read()
        # Convert markdown to HTML
        html_content = markdown.markdown(readme_content)
        return f"""
        <html>
        <head>
            <title>LAVIS - Language-Vision Intelligence</title>
            <style>
                body {{ 
                    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;
                    margin: 0;
                    padding: 20px;
                    line-height: 1.6;
                    color: #333;
                    background-color: #f6f8fa;
                }}
                .container {{
                    max-width: 900px;
                    margin: 0 auto;
                    background: white;
                    padding: 30px;
                    border-radius: 8px;
                    box-shadow: 0 1px 3px rgba(0,0,0,0.1);
                }}
                pre {{ 
                    background: #f6f8fa; 
                    padding: 15px; 
                    overflow-x: auto;
                    border-radius: 6px;
                    border: 1px solid #e1e4e8;
                }}
                code {{ 
                    background: #f6f8fa; 
                    padding: 2px 5px;
                    border-radius: 3px;
                    font-family: 'Courier New', monospace;
                }}
                h1, h2, h3 {{
                    color: #24292e;
                }}
                a {{
                    color: #0366d6;
                    text-decoration: none;
                }}
                a:hover {{
                    text-decoration: underline;
                }}
            </style>
        </head>
        <body>
            <div class="container">
                {html_content}
            </div>
        </body>
        </html>
        """
    except Exception as e:
        return f"<h1>Error: {str(e)}</h1>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)
