from flask import Flask, render_template_string

app = Flask(__name__)

@app.route("/")
def home():

    profile = {
        "username": "lordcia",
        "bio": "Developer • Designer • Digital Creator",
        "avatar": "https://i.imgur.com/yourimage.png",

        # 🔥 CUSTOM BADGES
        # color = any hex color
        # icon = emoji or short text
        "badges": [
            {"text": "Python Dev", "color": "#3776AB", "icon": "🐍"},
            {"text": "Open Source", "color": "#28a745", "icon": "💚"},
            {"text": "UI/UX", "color": "#ff4d6d", "icon": "🎨"},
            {"text": "Flask", "color": "#000000", "icon": "🔥"},
        ],

        # 🔗 LINKS
        "links": [
            {"name": "GitHub", "url": "https://github.com/yourusername"},
            {"name": "Twitter", "url": "https://twitter.com/yourusername"},
            {"name": "Instagram", "url": "https://instagram.com/yourusername"},
            {"name": "Discord", "url": "https://discord.gg/yourinvite"},
        ]
    }

    return render_template_string(TEMPLATE, profile=profile)


TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>{{ profile.username }}</title>
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<style>
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
    font-family: 'Segoe UI', sans-serif;
}

body {
    height: 100vh;
    background: linear-gradient(-45deg, #0f0c29, #302b63, #24243e, #000000);
    background-size: 400% 400%;
    animation: gradient 12s ease infinite;
    display: flex;
    justify-content: center;
    align-items: center;
    color: white;
}

@keyframes gradient {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

.container {
    width: 100%;
    max-width: 420px;
    padding: 20px;
}

.card {
    background: rgba(255, 255, 255, 0.08);
    backdrop-filter: blur(18px);
    padding: 35px;
    border-radius: 25px;
    text-align: center;
    box-shadow: 0 0 60px rgba(0, 0, 0, 0.6);
}

.avatar {
    width: 120px;
    height: 120px;
    border-radius: 50%;
    margin-bottom: 15px;
    border: 3px solid white;
}

h1 {
    margin-bottom: 8px;
}

.bio {
    font-size: 14px;
    opacity: 0.8;
    margin-bottom: 18px;
}

/* BADGES */
.badges {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 8px;
    margin-bottom: 20px;
}

.badge {
    padding: 6px 12px;
    border-radius: 999px;
    font-size: 12px;
    font-weight: 600;
    color: white;
    display: flex;
    align-items: center;
    gap: 5px;
    transition: 0.3s ease;
}

.badge:hover {
    transform: scale(1.08);
    filter: brightness(1.2);
}

/* LINKS */
.links {
    display: flex;
    flex-direction: column;
    gap: 12px;
}

.link-btn {
    text-decoration: none;
    padding: 12px;
    border-radius: 14px;
    background: rgba(255, 255, 255, 0.12);
    color: white;
    transition: 0.3s ease;
    font-weight: 500;
}

.link-btn:hover {
    background: white;
    color: black;
    transform: scale(1.05);
}

footer {
    margin-top: 20px;
    font-size: 11px;
    opacity: 0.5;
}
</style>
</head>

<body>
<div class="container">
    <div class="card">
        <img src="{{ profile.avatar }}" class="avatar">
        <h1>@{{ profile.username }}</h1>
        <p class="bio">{{ profile.bio }}</p>

        <div class="badges">
            {% for badge in profile.badges %}
                <div class="badge" style="background: {{ badge.color }}">
                    <span>{{ badge.icon }}</span>
                    <span>{{ badge.text }}</span>
                </div>
            {% endfor %}
        </div>

        <div class="links">
            {% for link in profile.links %}
                <a href="{{ link.url }}" target="_blank" class="link-btn">
                    {{ link.name }}
                </a>
            {% endfor %}
        </div>

        <footer>
            ⚡ Powered by Flask
        </footer>
    </div>
</div>
</body>
</html>
"""

if __name__ == "__main__":
    app.run(debug=True)
