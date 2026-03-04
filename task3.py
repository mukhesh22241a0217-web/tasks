from flask import Flask, render_template_string
from datetime import datetime

app = Flask(__name__)

# Base template + child template combined
template = """
<!DOCTYPE html>
<html>
<head>
    <title>{{ title }}</title>
</head>

<body>

<nav>
    <a href="/">Home</a> |
    <a href="/about">About</a>
</nav>

<hr>

<h1>Welcome, {{ username }}!</h1>

<p>Today is {{ date }}</p>

<ul>
{% for item in items %}
    <li>{{ item }}</li>
{% endfor %}
</ul>

</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(
        template,
        title="Home Page",
        username="John",
        date=datetime.now().strftime("%Y-%m-%d"),
        items=['Apple', 'Banana', 'Orange']
    )

@app.route('/about')
def about():
    return render_template_string("""
        <h1>About Page</h1>
        <p>This is a single-file Flask application.</p>
        <a href="/">Go Back</a>
    """)

if __name__ == '__main__':
    app.run(debug=True)