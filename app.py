from flask import Flask, render_template, request, jsonify
import json
import os
import threading
from downloader import start_download_task

app = Flask(__name__)

WISHLIST_FILE = 'wishlist.json'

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

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/wishlist', methods=['GET'])
def get_wishlist():
    return jsonify(load_wishlist())

@app.route('/api/wishlist', methods=['POST'])
def add_to_wishlist():
    data = request.json
    url = data.get('url')
    if not url:
        return jsonify({'error': 'URL is required'}), 400
    
    wishlist = load_wishlist()
    wishlist.append({'url': url, 'status': 'pending', 'scheduled': False})
    save_wishlist(wishlist)
    return jsonify({'message': 'Added to wishlist', 'wishlist': wishlist})

@app.route('/api/download/instant', methods=['POST'])
def instant_download():
    # Start download in a separate thread
    thread = threading.Thread(target=start_download_task)
    thread.start()
    return jsonify({'message': 'Instant download started'})

@app.route('/api/schedule', methods=['POST'])
def toggle_schedule():
    data = request.json
    index = data.get('index')
    wishlist = load_wishlist()
    if 0 <= index < len(wishlist):
        wishlist[index]['scheduled'] = not wishlist[index]['scheduled']
        save_wishlist(wishlist)
        return jsonify({'message': 'Schedule updated', 'wishlist': wishlist})
    return jsonify({'error': 'Invalid index'}), 400

if __name__ == '__main__':
    if not os.path.exists('downloads'):
        os.makedirs('downloads')
    app.run(debug=True, port=5000)
