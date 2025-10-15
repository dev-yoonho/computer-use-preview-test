# Computer Use Preview

## Quick Start

This section will guide you through setting up and running the Computer Use Preview model. Follow these steps to get started.

### 1. Installation

**Clone the Repository**

```bash
git clone https://github.com/google/computer-use-preview-test.git
cd computer-use-preview-test
```

**Set up Python Virtual Environment and Install Dependencies**

```powershell
python -m venv .venv
.venv/Scripts/activate
pip install -r requirements.txt
```

**Install Playwright and Browser Dependencies**

```powershell
# Install system dependencies required by Playwright for Chrome
playwright install 
playwright install --force chrome
```

### 2. Configuration
.env 파일이 없을 경우, 루트 폴더에 생성 후 
```.env
GEMINI_API_KEY="개인 키 입력" 
```

### 3. Running the Tool

The primary way to use the tool is via the `main.py` script.

**General Command Structure:(중요! 실행할 때 입력하시면 됩니다.)**

```bash
python main.py --query "Go to Google and type 'Hello World' into the search bar" --keep_browser_open
```

## Agent CLI

The `main.py` script is the command-line interface (CLI) for running the browser agent.

### Command-Line Arguments

| Argument | Description | Required | Default | Supported Environment(s) |
|-|-|-|-|-|
| `--query` | The natural language query for the browser agent to execute. | Yes | N/A | All |
| `--env` | The computer use environment to use. Must be one of the following: `playwright`, or `browserbase` | No | N/A | All |
| `--initial_url` | The initial URL to load when the browser starts. | No | https://www.google.com | All |
| `--highlight_mouse` | If specified, the agent will attempt to highlight the mouse cursor's position in the screenshots. This is useful for visual debugging. | No | False (not highlighted) | `playwright` |

### Environment Variables

| Variable | Description | Required |
|-|-|-|
| GEMINI_API_KEY | Your API key for the Gemini model. | Yes |
