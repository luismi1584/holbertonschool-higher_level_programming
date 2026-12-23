#!/usr/bin/env python3
"""Display products from JSON, CSV and SQLite using Flask."""

import csv
import json
import sqlite3
from contextlib import closing
from pathlib import Path

from flask import Flask, render_template, request

app = Flask(__name__)
BASE_DIR = Path(__file__).resolve().parent


def read_json():
    """Read product data from the JSON file."""
    with (BASE_DIR / 'products.json').open(
        'r', encoding='utf-8'
    ) as file:
        return json.load(file)


def read_csv():
    """Read and normalize product data from the CSV file."""
    products = []

    with (BASE_DIR / 'products.csv').open(
        'r', encoding='utf-8', newline=''
    ) as file:
        reader = csv.DictReader(file)

        for row in reader:
            row['id'] = int(row['id'])
            row['price'] = float(row['price'])
            products.append(row)

    return products



def read_sql():
    """Read product data from the SQLite database."""
    database = BASE_DIR / 'products.db'
    uri = database.as_uri() + '?mode=ro'

    with closing(sqlite3.connect(uri, uri=True)) as conn:
        conn.row_factory = sqlite3.Row

        cursor = conn.execute(
            'SELECT id, name, category, price '
            'FROM Products ORDER BY id'
        )

        return [dict(row) for row in cursor.fetchall()]


@app.route('/')
def home():
    """Render the homepage."""
    return render_template('index.html')


@app.route('/about')
def about():
    """Render the about page."""
    return render_template('about.html')


@app.route('/contact')
def contact():
    """Render the contact page."""
    return render_template('contact.html')


@app.route('/items')
def items():
    """Render the items page."""
    with (BASE_DIR / 'items.json').open(
        'r', encoding='utf-8'
    ) as file:
        data = json.load(file)

    return render_template('items.html', items=data.get('items', []))


@app.route('/products')
def products():
    """Display products from the selected data source."""
    source = request.args.get('source')
    product_id = request.args.get('id')

    if source not in ('json', 'csv', 'sql'):
        return render_template(
            'product_display.html',
            products=[],
            error='Wrong source'
        )

    try:
        if source == 'json':
            product_list = read_json()
        elif source == 'csv':
            product_list = read_csv()
        else:
            product_list = read_sql()

        if not isinstance(product_list, list):
            raise ValueError('Expected a list of products')

        for product in product_list:
            if not isinstance(product, dict):
                raise ValueError('Expected a product dictionary')

            product['id'] = int(product['id'])
            product['price'] = float(product['price'])
            product['name']
            product['category']

    except sqlite3.Error:
        app.logger.exception('Unable to read product database')
        return render_template(
            'product_display.html',
            products=[],
            error='Database error'
        )

    except (OSError, ValueError, TypeError, KeyError, csv.Error):
        return render_template(
            'product_display.html',
            products=[],
            error='Unable to load products'
        )

    if product_id is not None:
        try:
            requested_id = int(product_id)
        except ValueError:
            requested_id = None

        product_list = [
            product for product in product_list
            if product['id'] == requested_id
        ]

        if not product_list:
            return render_template(
                'product_display.html',
                products=[],
                error='Product not found'
            )

    return render_template(
        'product_display.html',
        products=product_list,
        error=None
    )


if __name__ == '__main__':
    app.run(debug=True, port=5000)
