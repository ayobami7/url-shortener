from flask import Flask, request, jsonify, render_template, redirect
import string
import random   
import json
import os

app = Flask(__name__)

DB_FILE = 'urls.json'

def load_urls():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, 'r') as f:
            return json.load(f)
    return {}

def save_urls(urls):
    with open(DB_FILE, 'w') as f:
        json.dump(urls, f, indent=4)

#generate unique id using uuid
def generate_short_code(length=6):
    characters = string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for _ in range(length))

def get_unique_short_code(urls):
    while True:
        code = generate_short_code()
        if code not in urls:
            return code
        
app.route('/')
def home():
    return render_template('home.html')

@app.route('/shorten', methods=['POST'])
def shorten_url():
    data = request.get_json()
    long_url = data.get('long_url').strip()
    custom_alias = data.get('custom_alias', '').strip()
    
    if not long_url:
        return jsonify({'error': 'URL is required'}), 400
    
    if not long_url.startswith(('http://', 'https://')):
        return jsonify({'error': 'URL must start with http:// or https://'}), 400
    
    urls = load_urls()
    
    # Check if URL already exists
    for code, url in urls.items():
        if url == long_url:
            short_url = request.host_url + code
            return jsonify({'short_url': short_url}), 200
    
    short_code = get_unique_short_code(urls)
    urls[short_code] = long_url
    save_urls(urls)
    
    short_url = request.host_url + short_code
    return jsonify({'short_url': short_url}), 200

@app.route('/urls', methods=['GET'])
def get_urls():
    urls = load_urls()
    return jsonify(urls), 200

@app.route('/<short_code>')
def redirect_url(short_code):
    urls = load_urls()
    long_url = urls.get(short_code)
    if long_url:
        return redirect(long_url)
    return "URL not found", 404

if __name__ == '__main__':
    print("Starting the URL Shortener app...")
    app.run(debug=True)
