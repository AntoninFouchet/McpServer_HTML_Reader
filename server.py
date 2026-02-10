from fastmcp import FastMCP
import requests
from bs4 import BeautifulSoup

mcp = FastMCP("HTML")


@mcp.tool()
def read_web_page(url: str) -> str:
    """
    Visit a URL, download the HTML, and extract the visible text.
    """
    try:
        # We pretend to be a real browser
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }

        # Download the page
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()  # Raises an error if 404 or 500

        # Cleaning
        soup = BeautifulSoup(response.text, 'html.parser')

        # We remove the scripts and the style
        for script in soup(["script", "style"]):
            script.extract()

        # We retrieve the clean text
        text = soup.get_text(separator=' ', strip=True)

        # We limit the size
        return f"Contents of {url} :\n\n{text[:8000]}..."

    except requests.exceptions.RequestException as e:
        return f"Error accessing page : {str(e)}"
    except Exception as e:
        return f"Unexpected error : {str(e)}"


if __name__ == "__main__":
    mcp.run()
