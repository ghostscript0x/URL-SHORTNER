# ✨ UltraLink — Smart URL Shortener ✨

[![Vercel Deployment Status](https://vercelbadge.vercel.app/api/ghostscript0x/ultralink-shortner)](https://vercel.com/ghostscript0x/ultralink-shortner)

Welcome to **UltraLink**, a sleek, modern, and highly responsive URL shortening service built with Flask and PostgreSQL. Say goodbye to long, unwieldy URLs and embrace the elegance of concise links with powerful features like expiration dates and a dazzling user experience.

## 🚀 Features

-   **Instant URL Shortening**: Transform long URLs into short, memorable UltraLinks in seconds.
-   **Custom Expiration**: Set an optional expiration date and time for your short links, ensuring they don't last forever.
-   **PostgreSQL Backend**: Robust and scalable data storage using PostgreSQL, not SQLite.
-   **Modern & Responsive UI**: Beautifully designed with TailwindCSS, featuring an elegant gradient background, centered card layout, and smooth animations for a polished feel.
-   **Copy-to-Clipboard**: Effortlessly copy your newly generated short URL with a single click.
-   **Graceful Error Handling**: Friendly, modern error pages for invalid or expired links.
-   **Sleek Toast Notifications**: Get immediate, animated feedback for actions and errors.
-   **Beginner-Friendly & Extensible**: Clean, minimal, and well-commented codebase for easy understanding and future enhancements.

## 🌟 Glimpse of the Magic

<!--
    NOTE TO USER: You can replace these placeholders with actual GIFs or screenshots of your deployed application!
    For example, use a tool like LICEcap or ScreenToGif to capture these animations.
-->

-   **Homepage Interaction:** Watch the title glow and elements gracefully fade in as you interact with the input field and button.
    <!-- Add GIF/Screenshot of homepage here -->

-   **Shortening in Action:** See the seamless transition from input to result, complete with the elegant card display and copy confirmation.
    <!-- Add GIF/Screenshot of shortening process and result page here -->

-   **Toast Notifications:** Experience the subtle yet informative toast messages sliding in and out on success or error.
    <!-- Add GIF/Screenshot of toast notifications here -->

## 🛠️ Technologies Used

-   **Backend**: Python 🐍, Flask
-   **Database**: PostgreSQL 🐘
-   **Frontend**: Jinja2 (Templating), TailwindCSS (Styling), Vanilla JavaScript
-   **Deployment**: Vercel 🚀
-   **Dependencies**: `psycopg2-binary`, `python-dotenv`, `shortuuid`

## 📝 Setup Guide

### 1. Clone the Repository

```bash
git clone https://github.com/ghostscript0x/ultralink-shortner.git # (Assuming you'll create a repo with this name)
cd ultralink-shortner
```

### 2. PostgreSQL Configuration

1.  **Install PostgreSQL**: If you don't have it, download from [PostgreSQL Official Website](https://www.postgresql.org/download/).

2.  **Create Database and User**: Open your PostgreSQL client (e.g., `psql` or `pgAdmin`) and run:

    ```sql
    CREATE DATABASE ultralink_db;
    CREATE USER ultralink_user WITH PASSWORD 'your_secure_password';
    GRANT ALL PRIVILEGES ON DATABASE ultralink_db TO ultralink_user;
    ```
    *Replace `'your_secure_password'` with a strong, unique password.*

3.  **Environment Variables**: Create a `.env` file in the project root:

    ```
    DATABASE_URL="postgresql://ultralink_user:your_secure_password@localhost:5432/ultralink_db"
    SECRET_KEY="a_very_long_and_random_string_for_security" # Generate a strong, random key!
    ```
    *Ensure `ultralink_user`, `your_secure_password`, `localhost:5432`, and `ultralink_db` match your setup.* 
    *The `SECRET_KEY` is crucial for Flask's security.*

### 3. Install Dependencies

It's highly recommended to use a virtual environment:

```bash
python -m venv venv
# Activate virtual environment:
# On Windows:
.\venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

pip install -r requirements.txt
```

### 4. Run the Application Locally

```bash
python main.py
```

The application will be available at `http://127.0.0.1:5000`.

## 🚀 Deployment to Vercel

UltraLink is configured for seamless deployment on Vercel.

1.  **Install Vercel CLI**: `npm install -g vercel`
2.  **Login**: `vercel login`
3.  **Deploy**: Navigate to your project root and run `vercel`.
    *   Follow the CLI prompts. Choose `N` for linking to an existing project and accept defaults for project name and directory.
4.  **Environment Variables on Vercel**: After deployment, go to your Vercel project dashboard (**Settings -> Environment Variables**) and add:
    *   `DATABASE_URL`: Your PostgreSQL connection string (same as in `.env`).
    *   `SECRET_KEY`: Your strong secret key (same as in `.env`).
    *   Ensure these are configured for Production and Preview environments.
5.  **Redeploy**: Trigger a redeploy from the Vercel dashboard to apply the environment variables.

Your UltraLink will then be live at the URL provided by Vercel!

## 💖 Made by GhostScript

This project was crafted with passion and a touch of digital aura by **GhostScript** (GitHub: [@ghostscript0x](https://github.com/ghostscript0x)).

Feel free to explore, fork, and contribute!
