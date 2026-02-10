from fastmcp import FastMCP
import requests
from bs4 import BeautifulSoup

mcp = FastMCP("HTML")


@mcp.tool()
def lire_page_web(url: str) -> str:
    """
    Visite une URL, télécharge le HTML et extrait le texte visible..
    """
    try:
        # On se fait passer pour un vrai navigateur
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }

        # Téléchargement de la page
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()  # Lève une erreur si 404 ou 500

        # Nettoyage
        soup = BeautifulSoup(response.text, 'html.parser')

        # On supprime les scripts et le style
        for script in soup(["script", "style"]):
            script.extract()

        # 4. On récupère le texte propre
        text = soup.get_text(separator=' ', strip=True)

        # On limite la taille
        return f"Contenu de {url} :\n\n{text[:8000]}..."

    except requests.exceptions.RequestException as e:
        return f"Erreur lors de l'accès à la page : {str(e)}"
    except Exception as e:
        return f"Erreur inattendue : {str(e)}"


if __name__ == "__main__":
    mcp.run()