import requests
import json
import os
from data_checker import is_data_available

WISHLIST_FILE = 'wishlist.json'
DOWNLOAD_DIR = 'downloads'

def load_wishlist():
    if not os.path.exists(WISHLIST_FILE):
        return []
    with open(WISHLIST_FILE, 'r') as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

def save_wishlist(wishlist):
    with open(WISHLIST_FILE, 'w') as f:
        json.dump(wishlist, f, indent=4)

def download_file(url, index, wishlist):
    try:
        local_filename = os.path.join(DOWNLOAD_DIR, url.split('/')[-1])
        if not local_filename:
            local_filename = os.path.join(DOWNLOAD_DIR, f"file_{index}")
            
        with requests.get(url, stream=True) as r:
            r.raise_for_status()
            with open(local_filename, 'wb') as f:
                for chunk in r.iter_content(chunk_size=8192):
                    if not is_data_available():
                        print("Data limit reached! Pausing download.")
                        wishlist[index]['status'] = 'paused (no data)'
                        save_wishlist(wishlist)
                        return False
                    f.write(chunk)
        
        wishlist[index]['status'] = 'completed'
        save_wishlist(wishlist)
        return True
    except Exception as e:
        print(f"Error downloading {url}: {e}")
        wishlist[index]['status'] = f'failed: {str(e)}'
        save_wishlist(wishlist)
        return False

def start_download_task(scheduled_only=False):
    wishlist = load_wishlist()
    for i, item in enumerate(wishlist):
        if item['status'] == 'completed':
            continue
        
        if scheduled_only and not item['scheduled']:
            continue
            
        if not is_data_available():
            print("No data available for starting downloads.")
            break
            
        print(f"Starting download: {item['url']}")
        item['status'] = 'downloading'
        save_wishlist(wishlist)
        
        success = download_file(item['url'], i, wishlist)
        if not success and not is_data_available():
            break

if __name__ == "__main__":
    # Test
    start_download_task()
