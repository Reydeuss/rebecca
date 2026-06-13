from .fetch import fetch_top_stories
from .vectorize import vectorize_titles
from .cluster import cluster_vectors
from .output import print_clusters

def main():
    print("Fetching top Hacker News stories...")
    stories = fetch_top_stories(limit=200)
    if not stories:
        print("No stories fetched.")
        return

    titles = [s['title'] for s in stories]
    print(f"Fetched {len(stories)} stories. Vectorizing...")

    vectors = vectorize_titles(titles)
    print("Clustering...")
    labels = cluster_vectors(vectors, eps=0.5, min_samples=2)

    print_clusters(stories, labels)

if __name__ == "__main__":
    main()
