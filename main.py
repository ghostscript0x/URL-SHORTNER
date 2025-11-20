import os
import re
import shortuuid
import psycopg2
from datetime import datetime, timedelta
from flask import Flask, render_template, request, redirect, url_for, flash
from dotenv import load_dotenv

load_dotenv() # Load environment variables from .env file

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'super-secret-key') # Used for flashing messages

# Database Configuration
DATABASE_URL = os.environ.get('DATABASE_URL')

def get_db_connection():
    """Establishes and returns a new PostgreSQL database connection."""
    if not DATABASE_URL:
        raise ValueError("DATABASE_URL environment variable not set.")
    conn = psycopg2.connect(DATABASE_URL)
    return conn

def initialize_db():
    """
    Initializes the PostgreSQL database by creating the 'links' table if it doesn't already exist.
    The 'links' table stores original URLs, their shortened slugs, creation timestamps,
    and optional expiration timestamps.
    """
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS links (
                id SERIAL PRIMARY KEY,
                original_url TEXT NOT NULL,
                short_slug VARCHAR(10) UNIQUE NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                expires_at TIMESTAMP
            );
        """)
        conn.commit()
        cur.close()
        conn.close()
        print("Database initialized successfully.")
    except Exception as e:
        print(f"Error initializing database: {e}")

# Call to initialize the database when the application starts
with app.app_context():
    initialize_db()

@app.route('/')
def index():
    """Renders the homepage with the URL shortening form."""
    return render_template('index.html')

@app.route('/shorten', methods=['POST'])
def shorten_url():
    """
    Handles the URL shortening request.
    Validates the input URL, generates a unique short slug, and stores it in the database.
    """
    original_url = request.form['original_url']
    expiration_date_str = request.form.get('expiration_date')
    expiration_time_str = request.form.get('expiration_time')

    # Validate URL
    if not re.match(r'https?://(?:www\.)?.+', original_url):
        flash('Invalid URL. Please ensure it starts with http:// or https://', 'error')
        return redirect(url_for('index'))

    expires_at = None
    if expiration_date_str:
        try:
            # Combine date and time, default time to 23:59:59 if only date is provided
            if expiration_time_str:
                expires_at = datetime.strptime(f"{expiration_date_str} {expiration_time_str}", '%Y-%m-%d %H:%M')
            else:
                expires_at = datetime.strptime(expiration_date_str, '%Y-%m-%d') + timedelta(hours=23, minutes=59, seconds=59)

            if expires_at <= datetime.now():
                flash('Expiration date and time must be in the future.', 'error')
                return redirect(url_for('index'))
        except ValueError:
            flash('Invalid expiration date or time format.', 'error')
            return redirect(url_for('index'))

    short_slug = None
    max_retries = 5
    for _ in range(max_retries):
        # Generate a 6-8 character slug
        generated_slug = shortuuid.uuid()[:8]
        try:
            conn = get_db_connection()
            cur = conn.cursor()
            cur.execute(
                "INSERT INTO links (original_url, short_slug, expires_at) VALUES (%s, %s, %s) RETURNING short_slug",
                (original_url, generated_slug, expires_at)
            )
            short_slug = cur.fetchone()[0]
            conn.commit()
            cur.close()
            conn.close()
            break # Slug successfully inserted
        except psycopg2.IntegrityError:
            # Slug collision, retry with a new slug
            conn.rollback()
            cur.close()
            conn.close()
            continue
        except Exception as e:
            flash(f"An unexpected database error occurred: {e}", 'error')
            return redirect(url_for('index'))

    if short_slug:
        short_url = url_for('redirect_to_original', short_slug=short_slug, _external=True)
        return render_template('result.html', short_url=short_url)
    else:
        flash('Failed to generate a unique short URL after several attempts. Please try again.', 'error')
        return redirect(url_for('index'))

@app.route('/<short_slug>')
def redirect_to_original(short_slug):
    """
    Redirects to the original URL associated with the given short slug.
    If the slug is not found or has expired, renders an error page.
    """
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute(
            "SELECT original_url, expires_at FROM links WHERE short_slug = %s",
            (short_slug,)
        )
        link_data = cur.fetchone()
        cur.close()
        conn.close()

        if link_data:
            original_url, expires_at = link_data
            if expires_at and expires_at <= datetime.now():
                flash('This shortened URL has expired.', 'error')
                return render_template('error.html', message='This link has expired.')
            return redirect(original_url)
        else:
            flash('Short URL not found.', 'error')
            return render_template('error.html', message='Oops! This short URL does not exist.')
    except Exception as e:
        print(f"Error retrieving URL: {e}")
        flash('An internal server error occurred.', 'error')
        return render_template('error.html', message='An unexpected error occurred.')

@app.errorhandler(404)
def page_not_found(e):
    """Handles 404 errors with a custom error page."""
    return render_template('error.html', message='Page Not Found'), 404

if __name__ == '__main__':
    # It's good practice to ensure SECRET_KEY is set in a production environment
    if not app.secret_key or app.secret_key == 'super-secret-key':
        print("WARNING: SECRET_KEY is not set or using a default. Please set a strong SECRET_KEY environment variable for production.")
    app.run(debug=True) # debug=True should be False in production
