# Import necessary libraries
import requests
import os
import hashlib
from urllib.parse import urlparse

# Define the directory to store images
DOWNLOAD_DIR = "Fetched_Images"
# A list to store the hashes of downloaded images to prevent duplicates
downloaded_hashes = []

def get_file_hash(content):
    """
    Generates a SHA256 hash for the given content.
    This is used to uniquely identify an image by its content, not its filename.
    """
    return hashlib.sha256(content).hexdigest()

def download_image(url):
    """
    Downloads an image from a URL, handles errors, and saves it.
    
    Args:
        url (str): The URL of the image to download.
    """
    try:
        # Step 1: Fetch the image with a timeout
        print(f"Attempting to fetch image from: {url}")
        response = requests.get(url, timeout=15)
        
        # Step 2: Check for HTTP errors (e.g., 404 Not Found, 500 Server Error)
        response.raise_for_status()

        # Step 3: Implement HTTP header checks for respect and practicality
        content_type = response.headers.get('Content-Type', '')
        content_length = response.headers.get('Content-Length', '')
        
        # Check if the content is an image
        if 'image' not in content_type:
            print(f"✗ Skipping {url}: URL does not point to an image. Content-Type: {content_type}")
            return

        print(f"✓ Found valid image with a size of {int(content_length) / 1024:.2f} KB")

        # Step 4: Prevent duplicate downloads using content hashing
        image_hash = get_file_hash(response.content)
        if image_hash in downloaded_hashes:
            print(f"✗ Skipping {url}: This is a duplicate image based on its content.")
            return
        
        downloaded_hashes.append(image_hash)

        # Step 5: Extract or generate a safe filename
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        
        # Generate a fallback filename if the URL path doesn't have one
        if not filename or '.' not in filename:
            filename = f"downloaded_image_{len(downloaded_hashes)}.jpg"

        # Step 6: Construct the full file path and save the image
        filepath = os.path.join(DOWNLOAD_DIR, filename)
        
        with open(filepath, 'wb') as f:
            f.write(response.content)
            
        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")
        
    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error for {url}: {e}")
    except Exception as e:
        print(f"✗ An unexpected error occurred for {url}: {e}")

def main():
    """
    Main function to run the image fetcher program.
    """
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    print("WARNING: Be cautious when downloading from unknown sources.")
    print("Please enter one or more image URLs, separated by a comma.")
    
    # Get URLs from user and split them by comma
    urls_input = input("Enter the image URLs: ")
    urls = [url.strip() for url in urls_input.split(',')]
    
    # Create the directory if it doesn't exist
    os.makedirs(DOWNLOAD_DIR, exist_ok=True)
    
    # Loop through each URL and download the image
    for url in urls:
        if url: # Check if the URL is not empty
            download_image(url)
            print("-" * 20) # A separator for readability
            
    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()