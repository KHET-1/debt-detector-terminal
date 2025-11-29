---
title: ArchFlow MCP - Hacker Terminal UI
emoji: 🖥️
colorFrom: green
colorTo: black
sdk: gradio
sdk_version: 6.0.0
app_file: app.py
pinned: false
tags:
  - mcp-in-action-track
  - model-context-protocol
  - hackathon
  - terminal
  - project-analysis
---

# 🖥️ ArchFlow MCP - Hacker Terminal UI

A sick hacker terminal interface for ArchFlow MCP, built with Gradio 6 for the MCP 1st Birthday Hackathon!

## 🎯 Hackathon Submission

**Track:** MCP in Action
**Built for:** [MCP's 1st Birthday Hackathon](https://huggingface.co/MCP-1st-Birthday)

## 💡 What It Does

ArchFlow MCP analyzes your project descriptions and identifies potential "Sirens" - architectural decisions that might be overkill or costly for your needs. Think of it as a reality check for tech decisions!

**Example Sirens:**
- 🚨 **Microservices Overkill** - When a monolith would serve you better
- ⚠️ **Kubernetes Complexity** - When Docker Compose is enough
- 💰 **Cost Analysis** - Shows the real cost of architectural decisions

Plus, it generates practical roadmaps to help you actually ship your project!

## 🚀 Quick Start

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the App**
   ```bash
   python app.py
   ```

3. **Access the Terminal**
   Open your browser and go to: `http://localhost:7860`

## 🎨 Features

- **Hacker Aesthetic**: Pure black background, matrix green text, and glowing borders
- **ANSI Color Support**: Rich library for beautiful terminal outputs
- **Real-time Analysis**: Typing effects and loading animations
- **Siren Detection**: Identifies over-engineered architectural decisions
- **Roadmap Generation**: Practical implementation timelines
- **Responsive Design**: Works on desktop and mobile

## 📂 Project Structure

```
archflow-mcp/
├── app.py                      # Main Gradio 6 application
├── themes/
│   └── terminal.css           # Custom hacker theme CSS
├── utils/
│   ├── ansi_formatter.py      # ANSI/Rich text formatting
│   └── ascii_art.py           # ASCII art assets
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

## 🛠️ Tech Stack

- **Python 3.11+**
- **Gradio 6.0** - Modern UI framework
- **Rich** - Terminal formatting
- **Model Context Protocol** - For extensibility

## 🎬 Demo

[Demo Video](DEMO_LINK_HERE)

## 🔗 Social

[Social Media Post](SOCIAL_LINK_HERE)

## 📄 License

MIT License - See LICENSE file for details

## 🙏 Acknowledgments

Built for MCP's 1st Birthday Hackathon hosted by Anthropic and Gradio!
