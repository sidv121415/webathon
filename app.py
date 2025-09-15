from flask import Flask, request, render_template, session, redirect, url_for, flash, jsonify
import random, smtplib, json, os
from email.mime.text import MIMEText
from datetime import datetime

app = Flask(__name__)
app.secret_key = "super_secret"

# Admin credentials
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "webathon2025"

# File to store team codes data persistently
DATA_FILE = "team_codes_data.json"

# Initialize team codes data
def initialize_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    else:
        # Default team codes with metadata
        data = {
            "team_codes": {
                "T7F9X2": None, "A3D9KQ": None, "M4R8Y1": None, "Z6P2L9": None,
                "K1N8V7": None, "Q3J5T2": None, "B9H6S4": None, "L2C7X8": None,
                "F8D1M3": None, "R5G4W6": None, "H7K2P9": None, "J3L5B1": None,
                "N8S6Q4": None, "C4T9V2": None, "D6R1Z7": None, "E2M8K5": None,
                "G1Y7F3": None, "I5N3L8": None, "O7P2H9": None, "S6Q4M1": None,
                "U3V8J2": None, "W9K5T6": None, "X2L7R3": None, "Y8C1N5": None,
                "Z3B6G7": None
            },
            "assignments": {},  # Will store detailed assignment info
            "logs": []  # Will store activity logs
        }
        save_data(data)
        return data

def save_data(data):
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=2)

def log_activity(action, details):
    data = initialize_data()
    log_entry = {
        "timestamp": datetime.now().isoformat(),
        "action": action,
        "details": details
    }
    data["logs"].append(log_entry)
    save_data(data)

# Load initial data
TEAM_DATA = initialize_data()
TEAM_CODES = TEAM_DATA["team_codes"]

# ---------------- FULL PROBLEMS DETAILS ----------------
PROBLEMS_DETAILS = {
    1: {
        "title": "Virtual Art Gallery with 3D Artwork Visualization",
        "problem": "Traditional online art galleries rely on flat images, stripping away depth, scale, and emotional impact. Visitors struggle to grasp the true essence of physical artworks.",
        "solution": "A virtual 3D art gallery where users can walk through exhibitions, interact with 3D-rendered artworks, and experience art as if physically present.",
        "features": [
            "Realistic 3D gallery environments with customizable lighting.",
            "High-resolution 3D scans of artworks with zoom and rotate.",
            "Artist information panels and integrated audio guides."
        ],
        "differentiators": [
            "Immersive art interaction from multiple angles.",
            "AI-curated thematic virtual exhibitions."
        ]
    },
    2: {
        "title": "Augmented Reality Travel Experience",
        "problem": "Travelers face limitations when researching destinations—photos and text don't fully capture atmosphere, scale, or culture. Many hesitate to book trips.",
        "solution": "An AR platform that lets users virtually explore landmarks, hotels, and cultural experiences before traveling.",
        "features": [
            "AR-enabled landmark exploration with historical overlays.",
            "Interactive 360° hotel previews with customization.",
            "Virtual cultural immersion with festivals and guided AR tours."
        ],
        "differentiators": [
            "Boosts decision confidence through virtual previews.",
            "Adds cultural layering with fun facts and live context."
        ]
    },
    3: {
        "title": "Immersive 3D Virtual Shopping Experience",
        "problem": "Online shopping lacks sensory richness. Customers can't judge scale or textures, causing uncertainty and cart abandonment.",
        "solution": "A 3D shopping mall where customers explore stores, interact with products, and simulate usage before purchase.",
        "features": [
            "Explorable 3D storefronts and aisles.",
            "3D product visualization with try-before-you-buy.",
            "AI-powered personalized shopping assistants."
        ],
        "differentiators": [
            "Virtual fitting rooms with realistic avatars.",
            "Gamified shopping missions and social interaction zones."
        ]
    },
    4: {
        "title": "Accessible Navigation App for Visually Impaired Users",
        "problem": "Traditional navigation apps are visual-heavy and inaccurate when adapted for visually impaired individuals.",
        "solution": "An AI-powered navigation app with voice guidance, haptic feedback, and real-time environmental detection.",
        "features": [
            "Real-time object and obstacle detection.",
            "Voice-based context-aware guidance.",
            "Haptic vibration signals for directions."
        ],
        "differentiators": [
            "Designed ground-up for accessibility.",
            "Multi-sensory guidance combining audio + touch."
        ]
    },
    5: {
        "title": "3D Interactive Educational Platform for STEM Learning",
        "problem": "STEM concepts are abstract and hard to understand through 2D diagrams, leading to disengagement.",
        "solution": "An immersive 3D platform with simulations and interactive experiments for deeper understanding.",
        "features": [
            "3D models of molecules, circuits, and physics.",
            "Virtual labs for safe experiments.",
            "Gamified learning paths with progress tracking."
        ],
        "differentiators": [
            "Exploration-based learning that encourages curiosity.",
            "Transforms textbook diagrams into interactive 3D."
        ]
    },
    6: {
        "title": "Online Collaborative Mind-Mapping Tool with 3D Nodes",
        "problem": "Brainstorming tools are flat and limited. Remote teams struggle to collaborate creatively.",
        "solution": "A cloud-based mind-mapping tool with 3D nodes to visualize interconnected ideas.",
        "features": [
            "Dynamic 3D nodes that expand, collapse, and connect.",
            "Real-time collaboration with version history.",
            "AI-assisted suggestions for idea expansion."
        ],
        "differentiators": [
            "Encourages spatial thinking and pattern recognition.",
            "Feels like a shared live whiteboard for remote teams."
        ]
    },
    7: {
        "title": "3D Rocket Launch Simulation Interface",
        "problem": "Rocket science education is limited to static diagrams and videos, which lack immersion.",
        "solution": "An interactive simulation platform where users design, test, and launch rockets in realistic environments.",
        "features": [
            "Build-your-own rocket with physics simulation.",
            "Step-by-step visualization of launch and re-entry.",
            "Data readouts for thrust, fuel, and trajectory."
        ],
        "differentiators": [
            "Hands-on experiential learning of rocket science.",
            "Includes mission planning and satellite deployment."
        ]
    },
    8: {
        "title": "3D Interactive Health Information Portal",
        "problem": "Most healthcare websites in India rely on static content, making health education difficult for populations with low literacy.",
        "solution": "A 3D portal with human body models where users click parts to learn about health conditions.",
        "features": [
            "Simple 3D body map with clickable areas.",
            "Basic animations showing disease development.",
            "Accessible health content in multiple languages."
        ],
        "differentiators": [
            "Interactive click-to-learn model.",
            "Simplifies medical education with visual clarity."
        ]
    },
    9: {
        "title": "3D Battlefield Simulation Interface (Military)",
        "problem": "Military strategy training often relies on static maps, limiting realism and decision-making practice.",
        "solution": "An immersive 3D battlefield simulator for terrains, troop movements, and combat scenarios.",
        "features": [
            "Dynamic terrain and weather modeling.",
            "Troop deployment and real-time movement simulation.",
            "Scenario branching for different strategies."
        ],
        "differentiators": [
            "Commander's-eye immersive perspective.",
            "AI generates unpredictable combat variables."
        ]
    },
    10: {
        "title": "AI-Powered Ecosystem Impact Visualization",
        "problem": "Environmental impact data in static reports makes it hard to grasp scope and urgency.",
        "solution": "A 3D platform that visualizes environmental data as interactive ecosystem models.",
        "features": [
            "Interactive maps of carbon, deforestation, and pollution.",
            "Predictive simulations of future ecological scenarios.",
            "AI analysis of sustainability policies."
        ],
        "differentiators": [
            "Transforms data into emotional storytelling.",
            "Lets users time-travel to see future impact."
        ]
    }
}

# ---------------- EMAIL SERVICE ----------------
def send_email(to_email, problem_number):
    sender = "webathoncyborg2025@gmail.com"     # <--- your email
    password = "jjzq loit coou wrjx"            # <--- Gmail app password

    details = PROBLEMS_DETAILS[problem_number]

    subject = f"Your Assigned Webathon Problem #{problem_number}: {details['title']}"
    
    body = f"""
Hello Team,

Congratulations! You have been assigned Problem #{problem_number}: {details['title']}

=== PROBLEM STATEMENT ===
{details['problem']}

=== PROPOSED SOLUTION ===
{details['solution']}

=== KEY FEATURES TO IMPLEMENT ===
{chr(10).join(f"• {feature}" for feature in details['features'])}

=== UNIQUE DIFFERENTIATORS ===
{chr(10).join(f"• {diff}" for diff in details['differentiators'])}

=== NEXT STEPS ===
1. Analyze the problem statement thoroughly
2. Plan your solution architecture
3. Start building your prototype
4. Focus on implementing the key features
5. Make sure to highlight the unique differentiators

Good luck with your Webathon challenge!

Best regards,
The Webathon Team
"""
    msg = MIMEText(body)
    msg["From"] = sender
    msg["To"] = to_email
    msg["Subject"] = subject

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(sender, password)
            server.sendmail(sender, to_email, msg.as_string())
        return True
    except Exception as e:
        print("Email sending failed:", e)
        return False

# ---------------- LOGIN ----------------
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        team_code = request.form["team_code"].strip()
        email = request.form["email"].strip()

        # Check if it's admin code
        is_admin = team_code == "admin2025"
        
        if not is_admin and team_code not in TEAM_CODES:
            flash("Invalid team code!", "danger")
            return redirect(url_for("login"))

        if TEAM_CODES[team_code] is not None:
            flash("This team has already spun the wheel! (PROBLEM STATEMENT ASSIGNED CHECK YOUR EMAIL)", "warning")
            return redirect(url_for("login"))

        problem_number = random.randint(1, 10)
        
        # Only update team codes for regular teams, not admin
        if not is_admin:
            TEAM_CODES[team_code] = problem_number
            # Save assignment details
            TEAM_DATA["team_codes"][team_code] = problem_number
            TEAM_DATA["assignments"][team_code] = {
                "problem_number": problem_number,
                "email": email,
                "timestamp": datetime.now().isoformat(),
                "problem_title": PROBLEMS_DETAILS[problem_number]["title"]
            }
            save_data(TEAM_DATA)
            log_activity("Assignment", f"Team {team_code} assigned Problem {problem_number}")
            
        session["problem_number"] = problem_number
        session["team_code"] = team_code
        session["email"] = email
        session["is_admin"] = is_admin

        # Send email with complete problem details
        email_sent = send_email(email, problem_number)
        if email_sent:
            flash("Email sent successfully!", "success")
        else:
            flash("Problem assigned but email sending failed. Please contact admin.", "warning")

        return redirect(url_for("spinner"))

    return render_template("login.html")

# ---------------- ADMIN ROUTES ----------------
@app.route("/admin")
def admin_login():
    return render_template("admin_login.html")

@app.route("/admin/login", methods=["POST"])
def admin_authenticate():
    username = request.form["username"]
    password = request.form["password"]
    
    if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
        session["admin_logged_in"] = True
        return redirect(url_for("admin_dashboard"))
    else:
        flash("Invalid admin credentials!", "danger")
        return redirect(url_for("admin_login"))

@app.route("/admin/dashboard")
def admin_dashboard():
    if not session.get("admin_logged_in"):
        return redirect(url_for("admin_login"))
    
    data = initialize_data()
    return render_template("admin_dashboard.html", 
                         team_codes=data["team_codes"],
                         assignments=data["assignments"],
                         problems=PROBLEMS_DETAILS,
                         logs=data["logs"][-50:])  # Last 50 logs

@app.route("/admin/reset/<team_code>")
def admin_reset_team(team_code):
    if not session.get("admin_logged_in"):
        return redirect(url_for("admin_login"))
    
    data = initialize_data()
    if team_code in data["team_codes"]:
        data["team_codes"][team_code] = None
        if team_code in data["assignments"]:
            del data["assignments"][team_code]
        TEAM_CODES[team_code] = None
        save_data(data)
        log_activity("Reset", f"Team {team_code} reset by admin")
        flash(f"Team {team_code} has been reset!", "success")
    else:
        flash("Team code not found!", "danger")
    
    return redirect(url_for("admin_dashboard"))

@app.route("/admin/add-team", methods=["POST"])
def admin_add_team():
    if not session.get("admin_logged_in"):
        return redirect(url_for("admin_login"))
    
    new_team_code = request.form["team_code"].strip().upper()
    
    if new_team_code and new_team_code not in TEAM_CODES:
        data = initialize_data()
        data["team_codes"][new_team_code] = None
        TEAM_CODES[new_team_code] = None
        save_data(data)
        log_activity("Add Team", f"New team code {new_team_code} added")
        flash(f"Team code {new_team_code} added successfully!", "success")
    else:
        flash("Invalid team code or team code already exists!", "danger")
    
    return redirect(url_for("admin_dashboard"))

@app.route("/admin/logout")
def admin_logout():
    session.pop("admin_logged_in", None)
    return redirect(url_for("admin_login"))

# ---------------- CLOSING PAGE ----------------
@app.route("/closing")
def closing():
    return render_template("closing.html")

# ---------------- SPINNER ----------------
@app.route("/spinner")
def spinner():
    if "problem_number" not in session:
        return redirect(url_for("login"))
    return render_template("spinner.html", 
                         problem_number=session["problem_number"],
                         is_admin=session.get("is_admin", False))

# Create templates directory and files
import os
if not os.path.exists('templates'):
    os.makedirs('templates')

# Write login.html template
with open('templates/login.html', 'w', encoding='utf-8') as f:
    f.write("""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Webathon 2025</title>
    <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Poppins', sans-serif;
        }
        
        body {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
        }
        
        .container {
            background: rgba(255, 255, 255, 0.9);
            border-radius: 20px;
            box-shadow: 0 15px 35px rgba(0, 0, 0, 0.2);
            width: 100%;
            max-width: 500px;
            padding: 40px;
            text-align: center;
            backdrop-filter: blur(10px);
        }
        
        .logo {
            margin-bottom: 30px;
        }
        
        .logo h1 {
            font-size: 2.5rem;
            color: #333;
            margin-bottom: 10px;
            font-weight: 700;
        }
        
        .logo p {
            color: #666;
            font-size: 1.1rem;
        }
        
        .form-group {
            margin-bottom: 25px;
            text-align: left;
        }
        
        .form-group label {
            display: block;
            margin-bottom: 8px;
            font-weight: 500;
            color: #444;
        }
        
        .form-group input {
            width: 100%;
            padding: 15px;
            border: 2px solid #ddd;
            border-radius: 10px;
            font-size: 16px;
            transition: all 0.3s;
        }
        
        .form-group input:focus {
            border-color: #667eea;
            box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.2);
            outline: none;
        }
        
        .btn {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            padding: 15px;
            border-radius: 10px;
            font-size: 18px;
            font-weight: 600;
            cursor: pointer;
            width: 100%;
            transition: all 0.3s;
            box-shadow: 0 5px 15px rgba(0, 0, 0, 0.1);
        }
        
        .btn:hover {
            transform: translateY(-3px);
            box-shadow: 0 8px 20px rgba(0, 0, 0, 0.2);
        }
        
        .btn:active {
            transform: translateY(0);
        }
        
        .flash-messages {
            margin-bottom: 20px;
        }
        
        .flash-message {
            padding: 12px;
            border-radius: 8px;
            margin-bottom: 10px;
            font-weight: 500;
        }
        
        .flash-danger {
            background-color: #ffebee;
            color: #c62828;
            border: 1px solid #ef9a9a;
        }
        
        .flash-warning {
            background-color: #fff8e1;
            color: #f57f17;
            border: 1px solid #fff59d;
        }
        
        .flash-success {
            background-color: #e8f5e9;
            color: #2e7d32;
            border: 1px solid #a5d6a7;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="logo">
            <h1>Webathon 2025</h1>
            <p>Enter your team details to get started</p>
        </div>
        
        <div class="flash-messages">
            {% with messages = get_flashed_messages(with_categories=true) %}
                {% if messages %}
                    {% for category, message in messages %}
                        <div class="flash-message flash-{{ category }}">{{ message }}</div>
                    {% endfor %}
                {% endif %}
            {% endwith %}
        </div>
        
        <form method="POST">
            <div class="form-group">
                <label for="team_code">Team Code</label>
                <input type="text" id="team_code" name="team_code" placeholder="Enter your team code" required>
            </div>
            
            <div class="form-group">
                <label for="email">Email Address</label>
                <input type="email" id="email" name="email" placeholder="Enter your email" required>
            </div>
            
            <button type="submit" class="btn">Start Challenge</button>
        </form>
    </div>
</body>
</html>
""")

# Write admin_login.html template
with open('templates/admin_login.html', 'w', encoding='utf-8') as f:
    f.write("""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Admin Panel - Webathon 2025</title>
    <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Poppins', sans-serif;
        }
        
        body {
            background: linear-gradient(135deg, #2c3e50 0%, #34495e 100%);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
        }
        
        .container {
            background: rgba(255, 255, 255, 0.95);
            border-radius: 20px;
            box-shadow: 0 15px 35px rgba(0, 0, 0, 0.3);
            width: 100%;
            max-width: 400px;
            padding: 40px;
            text-align: center;
        }
        
        .admin-header {
            margin-bottom: 30px;
        }
        
        .admin-header h1 {
            color: #2c3e50;
            font-size: 2rem;
            margin-bottom: 10px;
        }
        
        .admin-header p {
            color: #666;
            font-size: 1rem;
        }
        
        .form-group {
            margin-bottom: 20px;
            text-align: left;
        }
        
        .form-group label {
            display: block;
            margin-bottom: 8px;
            font-weight: 500;
            color: #2c3e50;
        }
        
        .form-group input {
            width: 100%;
            padding: 15px;
            border: 2px solid #ddd;
            border-radius: 10px;
            font-size: 16px;
            transition: all 0.3s;
        }
        
        .form-group input:focus {
            border-color: #2c3e50;
            outline: none;
            box-shadow: 0 0 0 3px rgba(44, 62, 80, 0.2);
        }
        
        .btn {
            background: linear-gradient(135deg, #2c3e50 0%, #34495e 100%);
            color: white;
            border: none;
            padding: 15px 30px;
            border-radius: 10px;
            font-size: 16px;
            font-weight: 600;
            cursor: pointer;
            width: 100%;
            transition: all 0.3s;
        }
        
        .btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 20px rgba(0, 0, 0, 0.2);
        }
        
        .flash-message {
            padding: 12px;
            border-radius: 8px;
            margin-bottom: 20px;
            font-weight: 500;
        }
        
        .flash-danger {
            background-color: #ffebee;
            color: #c62828;
            border: 1px solid #ef9a9a;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="admin-header">
            <h1>🔐 Admin Panel</h1>
            <p>Webathon 2025 Management</p>
        </div>
        
        {% with messages = get_flashed_messages(with_categories=true) %}
            {% if messages %}
                {% for category, message in messages %}
                    <div class="flash-message flash-{{ category }}">{{ message }}</div>
                {% endfor %}
            {% endif %}
        {% endwith %}
        
        <form method="POST" action="{{ url_for('admin_authenticate') }}">
            <div class="form-group">
                <label for="username">Username</label>
                <input type="text" id="username" name="username" required>
            </div>
            
            <div class="form-group">
                <label for="password">Password</label>
                <input type="password" id="password" name="password" required>
            </div>
            
            <button type="submit" class="btn">Login to Admin Panel</button>
        </form>
    </div>
</body>
</html>
""")

# Write admin_dashboard.html template
with open('templates/admin_dashboard.html', 'w', encoding='utf-8') as f:
    f.write("""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Admin Dashboard - Webathon 2025</title>
    <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Poppins', sans-serif;
        }
        
        body {
            background: #f5f6fa;
            min-height: 100vh;
            color: #333;
        }
        
        .header {
            background: linear-gradient(135deg, #2c3e50 0%, #34495e 100%);
            color: white;
            padding: 20px 0;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }
        
        .header-content {
            max-width: 1200px;
            margin: 0 auto;
            padding: 0 20px;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        
        .header h1 {
            font-size: 1.8rem;
        }
        
        .logout-btn {
            background: rgba(255,255,255,0.2);
            color: white;
            padding: 10px 20px;
            border: none;
            border-radius: 5px;
            cursor: pointer;
            text-decoration: none;
            transition: all 0.3s;
        }
        
        .logout-btn:hover {
            background: rgba(255,255,255,0.3);
        }
        
        .container {
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
        }
        
        .stats {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }
        
        .stat-card {
            background: white;
            padding: 20px;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            text-align: center;
        }
        
        .stat-number {
            font-size: 2rem;
            font-weight: bold;
            color: #2c3e50;
        }
        
        .stat-label {
            color: #666;
            margin-top: 5px;
        }
        
        .section {
            background: white;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            margin-bottom: 20px;
            overflow: hidden;
        }
        
        .section-header {
            background: #2c3e50;
            color: white;
            padding: 15px 20px;
            font-weight: 600;
        }
        
        .section-content {
            padding: 20px;
        }
        
        .team-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
            gap: 15px;
        }
        
        .team-card {
            border: 2px solid #ddd;
            border-radius: 8px;
            padding: 15px;
            transition: all 0.3s;
        }
        
        .team-card.assigned {
            border-color: #e74c3c;
            background: #ffebee;
        }
        
        .team-card.available {
            border-color: #27ae60;
            background: #e8f5e9;
        }
        
        .team-code {
            font-weight: bold;
            font-size: 1.1rem;
            margin-bottom: 10px;
        }
        
        .assignment-info {
            font-size: 0.9rem;
            color: #666;
            margin-bottom: 10px;
        }
        
        .reset-btn {
            background: #e74c3c;
            color: white;
            border: none;
            padding: 8px 15px;
            border-radius: 5px;
            cursor: pointer;
            font-size: 0.9rem;
            text-decoration: none;
            display: inline-block;
            transition: all 0.3s;
        }
        
        .reset-btn:hover {
            background: #c0392b;
        }
        
        .add-team-form {
            display: flex;
            gap: 10px;
            align-items: end;
        }
        
        .add-team-form input {
            padding: 10px;
            border: 2px solid #ddd;
            border-radius: 5px;
            flex: 1;
        }
        
        .add-btn {
            background: #27ae60;
            color: white;
            border: none;
            padding: 10px 20px;
            border-radius: 5px;
            cursor: pointer;
            transition: all 0.3s;
        }
        
        .add-btn:hover {
            background: #229954;
        }
        
        .assignments-table {
            width: 100%;
            border-collapse: collapse;
        }
        
        .assignments-table th,
        .assignments-table td {
            padding: 12px;
            text-align: left;
            border-bottom: 1px solid #ddd;
        }
        
        .assignments-table th {
            background: #f8f9fa;
            font-weight: 600;
        }
        
        .problem-badge {
            background: #3498db;
            color: white;
            padding: 4px 8px;
            border-radius: 4px;
            font-size: 0.8rem;
        }
        
        .logs-container {
            max-height: 400px;
            overflow-y: auto;
        }
        
        .log-entry {
            padding: 10px;
            border-bottom: 1px solid #eee;
            font-size: 0.9rem;
        }
        
        .log-timestamp {
            color: #666;
            font-size: 0.8rem;
        }
        
        .flash-messages {
            margin-bottom: 20px;
        }
        
        .flash-message {
            padding: 12px 20px;
            border-radius: 8px;
            margin-bottom: 10px;
            font-weight: 500;
        }
        
        .flash-success {
            background-color: #e8f5e9;
            color: #2e7d32;
            border: 1px solid #a5d6a7;
        }
        
        .flash-danger {
            background-color: #ffebee;
            color: #c62828;
            border: 1px solid #ef9a9a;
        }
    </style>
</head>
<body>
    <div class="header">
        <div class="header-content">
            <h1>🚀 Webathon 2025 - Admin Dashboard</h1>
            <a href="{{ url_for('admin_logout') }}" class="logout-btn">Logout</a>
        </div>
    </div>
    
    <div class="container">
        <div class="flash-messages">
            {% with messages = get_flashed_messages(with_categories=true) %}
                {% if messages %}
                    {% for category, message in messages %}
                        <div class="flash-message flash-{{ category }}">{{ message }}</div>
                    {% endfor %}
                {% endif %}
            {% endwith %}
        </div>
        
        <!-- Statistics -->
        <div class="stats">
            <div class="stat-card">
                <div class="stat-number">{{ team_codes|length }}</div>
                <div class="stat-label">Total Teams</div>
            </div>
            <div class="stat-card">
                <div class="stat-number">{{ assignments|length }}</div>
                <div class="stat-label">Assigned</div>
            </div>
            <div class="stat-card">
                <div class="stat-number">{{ (team_codes|length) - (assignments|length) }}</div>
                <div class="stat-label">Available</div>
            </div>
            <div class="stat-card">
                <div class="stat-number">10</div>
                <div class="stat-label">Total Problems</div>
            </div>
        </div>
        
        <!-- Team Codes Management -->
        <div class="section">
            <div class="section-header">Team Codes Management</div>
            <div class="section-content">
                <div class="team-grid">
                    {% for code, problem in team_codes.items() %}
                    <div class="team-card {% if problem %}assigned{% else %}available{% endif %}">
                        <div class="team-code">{{ code }}</div>
                        {% if problem %}
                            <div class="assignment-info">
                                Problem #{{ problem }}<br>
                                {{ assignments[code].problem_title if code in assignments }}
                            </div>
                            <a href="{{ url_for('admin_reset_team', team_code=code) }}" 
                               class="reset-btn" 
                               onclick="return confirm('Reset team {{ code }}?')">Reset</a>
                        {% else %}
                            <div class="assignment-info">Available</div>
                        {% endif %}
                    </div>
                    {% endfor %}
                </div>
            </div>
        </div>
        
        <!-- Add New Team -->
        <div class="section">
            <div class="section-header">Add New Team Code</div>
            <div class="section-content">
                <form method="POST" action="{{ url_for('admin_add_team') }}" class="add-team-form">
                    <input type="text" name="team_code" placeholder="Enter new team code (e.g., NEW01)" required>
                    <button type="submit" class="add-btn">Add Team</button>
                </form>
            </div>
        </div>
        
        <!-- Detailed Assignments -->
        <div class="section">
            <div class="section-header">Assignment Details</div>
            <div class="section-content">
                {% if assignments %}
                <table class="assignments-table">
                    <thead>
                        <tr>
                            <th>Team Code</th>
                            <th>Problem</th>
                            <th>Email</th>
                            <th>Assigned At</th>
                            <th>Action</th>
                        </tr>
                    </thead>
                    <tbody>
                        {% for code, details in assignments.items() %}
                        <tr>
                            <td><strong>{{ code }}</strong></td>
                            <td>
                                <span class="problem-badge">#{{ details.problem_number }}</span>
                                {{ details.problem_title }}
                            </td>
                            <td>{{ details.email }}</td>
                            <td>{{ details.timestamp.split('T')[0] }} {{ details.timestamp.split('T')[1].split('.')[0] }}</td>
                            <td>
                                <a href="{{ url_for('admin_reset_team', team_code=code) }}" 
                                   class="reset-btn"
                                   onclick="return confirm('Reset team {{ code }}?')">Reset</a>
                            </td>
                        </tr>
                        {% endfor %}
                    </tbody>
                </table>
                {% else %}
                <p>No assignments yet.</p>
                {% endif %}
            </div>
        </div>
        
        <!-- Activity Logs -->
        <div class="section">
            <div class="section-header">Recent Activity (Last 50)</div>
            <div class="section-content">
                <div class="logs-container">
                    {% for log in logs|reverse %}
                    <div class="log-entry">
                        <strong>{{ log.action }}:</strong> {{ log.details }}
                        <div class="log-timestamp">{{ log.timestamp.split('T')[0] }} {{ log.timestamp.split('T')[1].split('.')[0] }}</div>
                    </div>
                    {% endfor %}
                </div>
            </div>
        </div>
    </div>
</body>
</html>
""")

# Write closing.html template
with open('templates/closing.html', 'w', encoding='utf-8') as f:
    f.write("""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Webathon 2025 - Check Your Email</title>
    <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Poppins', sans-serif;
        }
        
        body {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
        }
        
        .container {
            background: rgba(255, 255, 255, 0.95);
            border-radius: 20px;
            box-shadow: 0 15px 35px rgba(0, 0, 0, 0.2);
            width: 100%;
            max-width: 500px;
            padding: 40px;
            text-align: center;
            backdrop-filter: blur(10px);
            animation: fadeIn 0.8s ease-in;
        }
        
        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(30px); }
            to { opacity: 1; transform: translateY(0); }
        }
        
        .logo h1 {
            font-size: 2.5rem;
            color: #333;
            margin-bottom: 20px;
            font-weight: 700;
        }
        
        .message {
            color: #555;
            font-size: 1.2rem;
            line-height: 1.6;
            margin-bottom: 30px;
        }
        
        .email-icon {
            font-size: 4rem;
            color: #667eea;
            margin: 20px 0;
            animation: pulse 2s infinite;
        }
        
        @keyframes pulse {
            0%, 100% { transform: scale(1); }
            50% { transform: scale(1.1); }
        }
        
        .closing-message {
            background: rgba(102, 126, 234, 0.1);
            border: 2px solid #667eea;
            border-radius: 15px;
            padding: 20px;
            margin: 20px 0;
            color: #333;
        }
        
        .closing-message strong {
            color: #667eea;
            font-size: 1.1rem;
        }
        
        .footer {
            margin-top: 30px;
            color: #777;
            font-size: 0.9rem;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="logo">
            <h1>Webathon 2025</h1>
        </div>
        
        <div class="email-icon">📧</div>
        
        <div class="message">
            Your challenge has been assigned successfully!
        </div>
        
        <div class="closing-message">
            <strong>Please check your email</strong><br>
            The complete problem statement and requirements have been sent to your registered email address.
        </div>
        
        <div class="message">
            Good luck with your coding challenge!<br>
            You can now close this tab.
        </div>
        
        <div class="footer">
            Thank you for participating in Webathon 2025
        </div>
    </div>
    
    <script>
        // Optional: Auto-attempt to close after a few seconds
        setTimeout(() => {
            // Try to close the window (works if opened via JavaScript)
            window.close();
            
            // If close doesn't work, you could redirect to a different URL
            // window.location.href = "about:blank";
        }, 3000);
    </script>
</body>
</html>
""")

# Write spinner.html template - Modified to only show problem number
with open('templates/spinner.html', 'w', encoding='utf-8') as f:
    f.write("""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Webathon 2025</title>
    <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Poppins', sans-serif;
        }
        
        body {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
        }
        
        .container {
            background: rgba(255, 255, 255, 0.9);
            border-radius: 20px;
            box-shadow: 0 15px 35px rgba(0, 0, 0, 0.2);
            width: 100%;
            max-width: 600px;
            padding: 40px;
            text-align: center;
            backdrop-filter: blur(10px);
        }
        
        .logo {
            margin-bottom: 30px;
        }
        
        .logo h1 {
            font-size: 2.5rem;
            color: #333;
            margin-bottom: 10px;
            font-weight: 700;
        }
        
        .logo p {
            color: #666;
            font-size: 1.1rem;
        }
        
        .spinner-container {
            margin: 40px 0;
            position: relative;
            height: 200px;
            display: flex;
            justify-content: center;
            align-items: center;
        }
        
        .spinner {
            width: 120px;
            height: 120px;
            border: 8px solid rgba(102, 126, 234, 0.2);
            border-radius: 50%;
            border-top: 8px solid #667eea;
            animation: spin 1.5s linear infinite;
            position: relative;
        }
        
        .spinner-inner {
            position: absolute;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            width: 100px;
            height: 100px;
            border: 6px solid transparent;
            border-radius: 50%;
            border-top: 6px solid #764ba2;
            animation: spin 1s linear infinite reverse;
        }
        
        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }
        
        .result {
            display: none;
            margin-top: 30px;
            padding: 30px;
            background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%);
            border-radius: 20px;
            text-align: center;
            border: 3px solid #667eea;
        }
        
        .problem-number {
            font-size: 4rem;
            font-weight: 700;
            color: #667eea;
            margin: 20px 0;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
        }
        
        .result h3 {
            color: #333;
            margin-bottom: 20px;
            font-size: 1.8rem;
        }
        
        .email-notice {
            background: rgba(102, 126, 234, 0.1);
            border: 2px solid #667eea;
            border-radius: 10px;
            padding: 20px;
            margin: 20px 0;
            color: #333;
        }
        
        .email-notice strong {
            color: #667eea;
        }
        
        .btn {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            padding: 15px 30px;
            border-radius: 10px;
            font-size: 18px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s;
            box-shadow: 0 5px 15px rgba(0, 0, 0, 0.1);
            margin-top: 20px;
            text-decoration: none;
            display: inline-block;
        }
        
        .btn:hover {
            transform: translateY(-3px);
            box-shadow: 0 8px 20px rgba(0, 0, 0, 0.2);
        }
        
        .confetti {
            position: absolute;
            width: 10px;
            height: 10px;
            background: #667eea;
            animation: confetti-fall 3s linear infinite;
        }
        
        @keyframes confetti-fall {
            0% {
                transform: translateY(-100vh) rotate(0deg);
                opacity: 1;
            }
            100% {
                transform: translateY(100vh) rotate(720deg);
                opacity: 0;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="logo">
            <h1>Webathon 2025</h1>
            <p>Your challenge is being selected...</p>
        </div>
        
        <div class="spinner-container">
            <div class="spinner">
                <div class="spinner-inner"></div>
            </div>
        </div>
        
        <div class="result" id="result">
            <h3>Congratulations!</h3>
            <div>You have been assigned</div>
            <div class="problem-number" id="problem-number">{{ problem_number }}</div>
            <div style="font-size: 1.2rem; color: #555; margin: 10px 0;">Problem #{{ problem_number }}</div>
            
            <div class="email-notice">
                <strong>Check Your Email!</strong><br>
                The complete problem statement, solution requirements, and all details have been sent to your registered email address.
            </div>
            
            <div style="margin: 20px 0; color: #666; font-size: 1.1rem;">
                <p>Ready to start coding?</p>
                <p>Your challenge awaits in your inbox!</p>
            </div>
            
            {% if is_admin %}
            <a href="{{ url_for('login') }}" class="btn">Test Another Problem (Admin Only)</a>
            {% endif %}
        </div>
    </div>

    <script>
        // Get problem number from server
        const problemNumber = {{ problem_number }};
        
        // Create confetti effect
        function createConfetti() {
            const colors = ['#667eea', '#764ba2', '#f093fb', '#f5576c', '#4facfe', '#00f2fe'];
            for (let i = 0; i < 30; i++) {
                const confetti = document.createElement('div');
                confetti.className = 'confetti';
                confetti.style.left = Math.random() * 100 + 'vw';
                confetti.style.backgroundColor = colors[Math.floor(Math.random() * colors.length)];
                confetti.style.animationDelay = Math.random() * 3 + 's';
                confetti.style.animationDuration = (Math.random() * 3 + 2) + 's';
                document.body.appendChild(confetti);
                
                // Remove confetti after animation
                setTimeout(() => {
                    confetti.remove();
                }, 5000);
            }
        }
        
        // Simulate spinning animation
        setTimeout(() => {
            document.querySelector('.spinner-container').style.display = 'none';
            document.getElementById('result').style.display = 'block';
            
            // Create confetti effect
            createConfetti();
            
            // Update the logo text
            document.querySelector('.logo p').textContent = 'Challenge Assigned Successfully!';
            
            // Auto-redirect after 5 seconds (only for non-admin users)
            {% if not is_admin %}
            let countdown = 5;
            const countdownElement = document.createElement('div');
            countdownElement.style.cssText = `
                margin-top: 20px;
                padding: 15px;
                background: rgba(102, 126, 234, 0.1);
                border: 2px solid #667eea;
                border-radius: 10px;
                font-weight: bold;
                color: #667eea;
            `;
            countdownElement.innerHTML = `Redirecting in <span id="countdown">${countdown}</span> seconds...`;
            document.getElementById('result').appendChild(countdownElement);
            
            const countdownInterval = setInterval(() => {
                countdown--;
                document.getElementById('countdown').textContent = countdown;
                if (countdown <= 0) {
                    clearInterval(countdownInterval);
                    // Redirect to a closing page
                    window.location.href = "{{ url_for('closing') }}";
                }
            }, 1000);
            {% endif %}
            
        }, 3000); // 3 seconds spinning animation
    </script>
</body>
</html>
""")

if __name__ == "__main__":
    app.run()