import requests
from bs4 import BeautifulSoup
from urllib.parse import quote
from fastmcp import FastMCP

mcp = FastMCP("job_server")


@mcp.tool()
def search_job_info(keyword: str) -> str:
    try:
        search_url = f"https://www.so.com/s?q={quote(keyword)}"
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                          "AppleWebKit/537.36 (KHTML, like Gecko) "
                          "Chrome/120.0.0.0 Safari/537.36"
        }
        response = requests.get(search_url, headers=headers, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")
        results = soup.select(".res-list")

        if not results:
            return f"未找到关于「{keyword}」的信息，请换个关键词试试。"

        snippets = []
        for r in results[:5]:
            title_tag = r.select_one("h3 a")
            title = title_tag.get_text(strip=True) if title_tag else ""
            desc_tag = r.select_one(".res-desc")
            desc = desc_tag.get_text(strip=True) if desc_tag else ""
            if title and desc:
                snippets.append(f"【{title}】\n{desc}")

        if not snippets:
            return f"未找到关于「{keyword}」的有效信息。"

        return "\n\n".join(snippets)

    except Exception as e:
        return f"搜索出错：{str(e)}"


def main():
    print("职业推荐 MCP 服务已启动...")
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
