from hyperapi import HyperAPIClient
from hyperapi.exceptions import AuthenticationError, ParseError

# ─────────────────────────────────────────────
# AGENT 5 — Tax Document Automation (Parse)
# ─────────────────────────────────────────────

client = HyperAPIClient(
    api_key="your_api_key_here",
    base_url="https://apis.hyperbots.com"
)

def tax_document_automation(file_path: str):
    """
    Extracts text from locked or scanned tax documents
    (Form 16, TDS certificates, P&L statements)
    and pipes clean text to a tax computation engine.
    """
    try:
        print(f"Processing: {file_path}")
        result   = client.parse(file_path)
        ocr_text = result["result"]["ocr"]

        print("=== Tax Document Automation ===")
        print(f"Pages processed : {result['metadata'].get('pages', 'N/A')}")
        print(f"Time taken      : {result.get('duration_ms', 'N/A')} ms")
        print(f"\nExtracted text:\n{ocr_text}")
        return ocr_text

    except AuthenticationError:
        print("Error: Invalid API key. Check your key.")
    except ParseError as e:
        print(f"Error parsing document: {e}")
    finally:
        client.close()


if __name__ == "__main__":
    tax_document_automation("document.pdf")
