import requests
from bs4 import BeautifulSoup

url = "https://web.archive.org/web/20200518073855/https://www.empireonline.com/movies/features/best-movies-2/"
response = requests.get(url, timeout=60)
response.raise_for_status()

soup = BeautifulSoup(response.content, "html.parser")
movies = soup.select("h3.title")

if len(movies) != 100:
    raise ValueError(f"Expected 100 movies, found {len(movies)}")

with open("movies.txt", "w", encoding="utf-8") as file:
    for rank, movie in enumerate(reversed(movies), start=1):
        title = movie.get_text(strip=True).split(maxsplit=1)[1]
        file.write(f"{rank}) {title}\n")
