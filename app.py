import feedparser
import requests
from flask import Flask, render_template, request

app = Flask(__name__)


RSS_FEEDS = {
    'AL Daily': 'http://aldaily.com/rss/rss.xml',
    'WSJTech': 'https://feeds.a.dj.com/rss/RSSWSJD.xml',
    'Paris Review': 'https://www.theparisreview.org/blog/feed/',
    'NYR': 'newyorker.com/feed/everything',
    'NYT': 'https://rss.nytimes.com/services/xml/rss/nyt/HomePage.xml',
    #'NASA': 'https://www.nasa.gov/rss/dyn/breaking_news.rss',
    'BBC': 'http://feeds.bbci.co.uk/news/rss.xml',
    #'Reuters': 'http://feeds.reuters.com/reuters/topNews'
    'FP': 'https://foreignpolicy.com/feed/'
}

@app.route('/')
def index():
    articles = []
    for source, feed in RSS_FEEDS.items():
        try:
            headers = {'User-Agent': 'Mozilla/5.0'}
            response = requests.get(feed, headers=headers, timeout=10)
            parsed_feed = feedparser.parse(response.content)
            print(f"{source}: {len(parsed_feed.entries)} entries")
            entries = [(source, entry) for entry in parsed_feed.entries]
            articles.extend(entries)
        except Exception as e:
            print(f"Error loading feed from {source}: {e}")

    print("Parsed articles:", len(articles))

    articles = sorted(
    articles,
    key=lambda x: getattr(x[1], 'published_parsed', None) or 0,
    reverse=True
)

    page = request.args.get('page', 1, type=int)
    per_page = 10
    total_articles = len(articles)
    start = (page-1) * per_page
    end = start + per_page
    paginated_articles = articles[start:end]

    return render_template('index.html', articles=paginated_articles, page=page, total_pages = total_articles // per_page +1)

@app.route('/search')
def search():
    query = request.args.get('q')

    articles = []

    for source, feed in RSS_FEEDS.items():
        try:
            headers = {'User-Agent': 'Mozilla/5.0'}
            response = requests.get(feed, headers=headers, timeout=10)
            parsed_feed = feedparser.parse(response.content)
            print(f"{source}: {len(parsed_feed.entries)} entries")
            entries = [(source, entry) for entry in parsed_feed.entries]
            articles.extend(entries)
        except Exception as e:
            print(f"Error loading feed from {source}: {e}")
        

    results = [article for article in articles if query.lower() in article[1].title.lower()]

    return render_template('search_results.html', articles=results, query=query)

if __name__ == "__main__":
    app.run(debug=True)

