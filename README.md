# Top 100 movie scraper

The archived Empire article counts down from 100. This script selects the title headings, reverses their order and writes a UTF-8 list starting with rank 1. It stops before opening the output file if the page has an unexpected number of titles.

[Source code](top_movies.py) · [Offline tests](test_movies.py)

## Run on macOS

Open Terminal and run

```sh
git clone https://github.com/Samrat7052/movie-scraper.git
cd movie-scraper
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest -v
python top_movies.py
```

The last command needs internet access and replaces movies.txt in the current folder. The archive may be unavailable or may return a different page layout. The tests use synthetic HTML and do not contact the archive.

## Example output using fictional titles

```text
1) Night Train
2) Two Moons
```

[Source article in the Internet Archive](https://web.archive.org/web/20200518073855/https://www.empireonline.com/movies/features/best-movies-2/)

Built as part of Angela Yu’s *100 Days of Code* Python course. Documentation and offline tests were prepared with AI assistance.
