import requests
import os
from urllib.parse import urlparse
import hashlib

def get_filename_from_url(url):
    """
    Extracts the filename from a URL.
    If none is found, generates a unique one.
    """
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)

    if not filename:  # If URL ends with `/`
        filename = "downloaded_image.jpg"

    return filename


def generate_unique_filename(filename, content):
    """
    Generates a unique filename if a duplicate already exists.
    Uses a hash of the file content to avoid duplicates.
    """
    # Create hash of file content (first 8 chars for brevity)
    file_hash = hashlib.sha256(content).hexdigest()[:8]
    name, ext = os.path.splitext(filename)
    return f"{name}_{file_hash}{ext}"


def fetch_image(url):
    """
    Downloads an image from a given URL and saves it
    in the Fetched_Images directory.
    """
    try:
        # Create directory if it doesn't exist
        os.makedirs("Fetched_Images", exist_ok=True)

        # Fetch image with timeout
        response = requests.get(url, timeout=10, stream=True)
        response.raise_for_status()  # Raise error if status != 200

        # Check content type to ensure it's an image
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipped (not an image): {url}")
            return

        # Extract filename or generate one
        filename = get_filename_from_url(url)
        filepath = os.path.join("Fetched_Images", filename)

        # Prevent duplicates: check file content hash
        content = response.content
        if os.path.exists(filepath):
            new_filename = generate_unique_filename(filename, content)
            filepath = os.path.join("Fetched_Images", new_filename)

        # Save image in binary mode
        with open(filepath, "wb") as f:
            f.write(content)

        print(f"✓ Successfully fetched: {os.path.basename(filepath)}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")


def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Accept multiple URLs from user
    urls = input("Please enter image URL(s) (separate with spaces): ").split()

    for url in urls:
        fetch_image(url)

    print("\nConnection strengthened. Community enriched.")


if __name__ == "__main__":
    main()
