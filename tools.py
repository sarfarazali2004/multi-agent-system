from langchain.tools import tool
import requests #for srapping of data
from bs4 import BeautifulSoup    #from websites extracts data
from tavily import TavilyClient #for fetching data and websites
import os
from dotenv import load_dotenv
load_dotenv()
from rich import print #displays results nicley in terminal

tavily=TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@tool  #normal function converted into tool
def web_search(query:str)->str: #it gets query of str and returns str
    """Search the web for recent and reliable information on a topic.Returns Titles,URLs and snippets."""
    results=tavily.search(query=query,max_results=5)
    
    out=[]

    for r in results['results']:
        out.append(
            f"Title:{r['title']}\nURL:{r["url"]}\nSnippet:{r['content'][:300]}\n"
        )

    return "\n----\n".join(out)
  

@tool
def scrape_url(url: str) -> str:
    """Scrape and return clean text content from a given URL for deeper reading."""
    try:
        resp = requests.get(url, timeout=8, headers={"User-Agent": "Mozilla/5.0"}) #timeout- if response didn't came in 8sec don't openit
        soup = BeautifulSoup(resp.text, "html.parser")
        for tag in soup(["script", "style", "nav", "footer"]):
            tag.decompose()                      #removing these tags
        return soup.get_text(separator=" ", strip=True)[:3000]
    except Exception as e:
        return f"Could not scrape URL: {str(e)}"
print(scrape_url.invoke("https://www.hindustantimes.com/cricket/players/virat-kohli-3993/news"))