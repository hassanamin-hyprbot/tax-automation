# Agent 5 — Tax Document Automation

Extracts text from locked or scanned tax documents (Form 16s, TDS certificates, P&L statements) using the HyperAPI Parse API.

## Problem
Tax filing requires consolidating data from Form 16s, TDS certificates, investment proofs, and P&L statements — often arriving as scanned images or locked PDFs. Manual extraction is error-prone and creates last-minute filing pressure.

## How it works

```
Form 16 / TDS / P&L PDF  →  Parse API  →  Clean text  →  Tax computation engine
```

## Setup

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Add your API key
Copy `.env.example` to `.env` and fill in your credentials:
```bash
cp .env.example .env
```

Edit `.env`:
```
HYPERAPI_KEY=your_api_key_here
HYPERAPI_URL=https://apis.hyperbots.com
```

### 3. Run
```bash
python main.py
```

## API Used
| API | Endpoint | Cost |
|-----|----------|------|
| Parse | `/v1/parse` | $0.05/page |

## Input / Output
- **Input:** Form 16s, TDS certificates, P&L PDFs (including locked and scanned)
- **Output:** Clean extracted text ready for a tax computation engine

## Impact
Accurate, deadline-ready tax filings. No more manual transcription from scanned documents.
