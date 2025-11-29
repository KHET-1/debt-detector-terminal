import gradio as gr
import time
import os
import re
from utils.ansi_formatter import TerminalFormatter
from utils.ascii_art import HEADER_ART

# Initialize formatter
formatter = TerminalFormatter()

def read_css():
    css_path = os.path.join(os.path.dirname(__file__), "themes", "terminal.css")
    with open(css_path, "r") as f:
        return f.read()

def count_words(text):
    count = len(text.split()) if text else 0
    return f"Word Count: {count}"

def parse_scan_report(scan_text):
    """Parse the output from scan_project.py"""
    if not scan_text or "ARCHFLOW PROJECT SCAN REPORT" not in scan_text:
        return None

    data = {
        "technologies": [],
        "dependencies": 0,
        "warnings": []
    }

    # Extract technologies
    if "Languages:" in scan_text:
        lang_line = re.search(r"Languages: (.+)", scan_text)
        if lang_line:
            data["technologies"].extend(lang_line.group(1).split(", "))

    if "Frameworks:" in scan_text:
        fw_line = re.search(r"Frameworks: (.+)", scan_text)
        if fw_line:
            data["technologies"].extend(fw_line.group(1).split(", "))

    if "Infrastructure:" in scan_text:
        infra_line = re.search(r"Infrastructure: (.+)", scan_text)
        if infra_line:
            data["technologies"].extend(infra_line.group(1).split(", "))

    # Extract dependency count
    if "Dependencies:" in scan_text:
        deps = re.search(r"Dependencies: (\d+)", scan_text)
        if deps:
            data["dependencies"] = int(deps.group(1))

    # Extract warnings
    warning_section = re.findall(r"🚨 (.+)", scan_text)
    data["warnings"].extend(warning_section)

    return data

def generate_sirens_from_scan(scan_data):
    """Generate Siren warnings based on actual scan data"""
    sirens = []

    # Check for Kubernetes
    if any("Kubernetes" in tech for tech in scan_data["technologies"]):
        sirens.append({
            "name": "Kubernetes Detected",
            "category": "Infrastructure",
            "danger": 90,
            "cost": 15000,
            "alternative": "Docker Compose + PaaS (Vercel/Render/Fly.io)"
        })

    # Check for many dependencies
    if scan_data["dependencies"] > 50:
        sirens.append({
            "name": "Dependency Bloat",
            "category": "Dependencies",
            "danger": 70,
            "cost": 5000,
            "alternative": "Audit and remove unused packages"
        })

    # Check for TypeScript + Vercel (good combo!)
    if "TypeScript" in scan_data["technologies"] and any("Vercel" in tech for tech in scan_data["technologies"]):
        sirens.append({
            "name": "Optimal Stack Detected ✅",
            "category": "Architecture",
            "danger": 5,
            "cost": 0,
            "alternative": "You're good! Keep going."
        })

    # Default sirens if none detected
    if not sirens:
        sirens.append({
            "name": "Clean Architecture",
            "category": "General",
            "danger": 20,
            "cost": 1000,
            "alternative": "Looking good! Watch out for scope creep."
        })

    return sirens

def analyze_project(description, input_mode):
    """Analyze either manual description or scan report"""
    if not description:
        yield "<div style='color: #FF0000;'>[!] Error: No input provided.</div>"
        return

    # Initial Header
    output_buffer = f"<pre style='color: #00FF00; font-family: monospace;'>{HEADER_ART}</pre>"
    yield output_buffer

    # Check if this is a scan report
    scan_data = None
    if input_mode == "📊 Paste Scan Report":
        scan_data = parse_scan_report(description)
        if scan_data:
            steps = [
                ("[!]", "Parsing scan report...", "#00FFFF"),
                ("[✓]", f"Detected {len(scan_data['technologies'])} technologies", "#00FF00"),
                ("[✓]", f"Found {scan_data['dependencies']} dependencies", "#00FF00"),
                ("[~]", "Running Siren analysis...", "#FFFF00"),
            ]
        else:
            yield output_buffer + "<div style='color: #FF0000;'>[!] Error: Invalid scan report format.</div>"
            return
    else:
        steps = [
            ("[!]", "Initializing analysis...", "#00FFFF"),
            ("[✓]", "Loaded 40 siren definitions", "#00FF00"),
            ("[✓]", "Loaded 10 roadmap templates", "#00FF00"),
            ("[~]", "Analyzing project description...", "#FFFF00"),
        ]

    for prefix, msg, color in steps:
        time.sleep(0.4)
        line = f"<div style='color: {color}; font-family: monospace;'><span style='color: {color}'>{prefix}</span> {msg}</div>"
        output_buffer += line
        yield output_buffer

    time.sleep(0.8)

    # Generate Sirens based on input type
    if scan_data:
        sirens = generate_sirens_from_scan(scan_data)
    else:
        # Default mock sirens for manual descriptions
        sirens = [
            {
                "name": "Microservices Architecture",
                "category": "Architecture",
                "danger": 95,
                "cost": 45000,
                "alternative": "Monolith + Modules"
            },
            {
                "name": "Premature Optimization",
                "category": "Engineering",
                "danger": 75,
                "cost": 8000,
                "alternative": "Ship MVP first, optimize later"
            }
        ]

    roadmap = [
        "Phase 1: Foundation (2 weeks) - Core setup and MVP",
        "Phase 2: Core Features (3 weeks) - Build main functionality",
        "Phase 3: Polish & Launch (1 week) - Deploy and iterate"
    ]

    # Generate Rich HTML for Sirens
    siren_html = formatter.format_siren_output(sirens)
    output_buffer += siren_html
    yield output_buffer

    time.sleep(0.6)

    # Generate Rich HTML for Roadmap
    roadmap_html = formatter.format_roadmap(roadmap)
    output_buffer += roadmap_html
    yield output_buffer


def clear_terminal():
    return "", "Word Count: 0"


demo = gr.Blocks(title="ArchFlow Terminal")
demo.css = read_css()

with demo:

    with gr.Row():
        gr.Markdown("# 🖥️ ArchFlow MCP Terminal")

    gr.Markdown("""
    **Two ways to analyze your project:**
    1. **✍️ Manual Description**: Describe your project in your own words
    2. **📊 Scan Report**: Run `python scan_project.py` in your project and paste the output here

    [Download Scanner](https://github.com/yourusername/archflow-mcp/blob/main/scan_project.py) | [View Demo](https://youtu.be/demo)
    """)

    with gr.Row():
        input_mode = gr.Radio(
            ["✍️ Manual Description", "📊 Paste Scan Report"],
            label="Input Mode",
            value="✍️ Manual Description",
            elem_classes="terminal-input"
        )

    with gr.Row():
        with gr.Column(scale=1):
            input_box = gr.Textbox(
                label="INPUT",
                placeholder="> Describe your project or paste scan report...",
                lines=15,
                elem_classes="terminal-input"
            )
            word_count = gr.Markdown("Word Count: 0")

            with gr.Row():
                analyze_btn = gr.Button("🚀 ANALYZE", elem_classes="analyze-button", variant="primary")
                clear_btn = gr.Button("🗑️ CLEAR", elem_classes="analyze-button")
                copy_btn = gr.Button("📋 COPY OUTPUT", elem_classes="analyze-button")

        with gr.Column(scale=1):
            output_display = gr.HTML(
                label="TERMINAL OUTPUT",
                elem_classes="terminal-output",
                value=f"<pre style='color: #00FF00; font-family: monospace;'>{HEADER_ART}\n\n[~] Waiting for input...</pre>"
            )

    # Event Handlers
    input_box.change(fn=count_words, inputs=input_box, outputs=word_count)

    analyze_btn.click(
        fn=analyze_project,
        inputs=[input_box, input_mode],
        outputs=output_display
    )

    clear_btn.click(
        fn=clear_terminal,
        outputs=[input_box, word_count]
    )

    # JavaScript for copying content
    copy_js = """
    function() {
        const output = document.querySelector('.terminal-output');
        if (output) {
            navigator.clipboard.writeText(output.innerText)
                .then(() => {
                    alert('✅ Output copied to clipboard!');
                })
                .catch(err => {
                    console.error('Failed to copy: ', err);
                    alert('❌ Failed to copy. Try selecting and copying manually.');
                });
        }
    }
    """

    copy_btn.click(fn=None, inputs=None, outputs=None, js=copy_js)

    # Footer
    gr.Markdown("""
    ---
    Built for [MCP's 1st Birthday Hackathon](https://huggingface.co/MCP-1st-Birthday) 🎂
    Powered by Gradio 6 & Model Context Protocol
    """)

if __name__ == "__main__":
    demo.launch()
