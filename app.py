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

#generate id using uuid
def generate_short_code(length=6):
    characters = string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for _ in range(length))