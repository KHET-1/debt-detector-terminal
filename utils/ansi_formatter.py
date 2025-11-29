from rich.console import Console
from rich.panel import Panel
from rich.text import Text

class TerminalFormatter:
    def __init__(self):
        # Initialize console with recording enabled to capture HTML
        self.console = Console(record=True, force_terminal=True, color_system="truecolor", width=80)

    def format_siren_output(self, sirens):
        self.console.clear() # Clear buffer
        
        self.console.print("[bold green]━━━━ DETECTED ANTI-PATTERNS ━━━━[/bold green]\n")

        for siren in sirens:
            self.console.print(f"[bold yellow]⚠️  {siren['name']}[/bold yellow]")
            self.console.print(f"[dim white]   Category: {siren['category']}[/dim white]")
            self.console.print(f"[bold red]   Danger Level: {siren['danger']}%[/bold red]")
            self.console.print(f"[bold cyan]   💰 Cost: ${siren['cost']:,}[/bold cyan]")
            self.console.print(f"[bold green]   💡 Alternative: {siren['alternative']}[/bold green]")
            self.console.print("")

        # Export as HTML for Gradio
        # We use a custom code format to ensure it looks like a terminal block
        html = self.console.export_html(
            inline_styles=True,
            code_format="<div class='terminal-output'>{code}</div>"
        )
        return html

    def format_roadmap(self, roadmap):
        self.console.clear()
        self.console.print("[bold green]━━━━ ROADMAP ━━━━[/bold green]\n")
        
        for phase in roadmap:
            self.console.print(f"[white]{phase}[/white]")
            
        return self.console.export_html(
            inline_styles=True,
            code_format="<div class='terminal-output'>{code}</div>"
        )

    def format_header(self):
        # This might be used if we want to render the header dynamically
        pass
