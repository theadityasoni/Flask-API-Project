from flask import Flask
app = Flask(__name__)

@app.route("/")
def profile():
    return """
    <!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Aditya — Portfolio</title>
  <style>
    body { font-family: Arial, sans-serif; margin:0; background:#f4f4f9; color:#333; }
    header { background:#4a90e2; color:white; padding:30px; text-align:center; }
    header h1 { margin:0; }
    nav { margin-top:15px; }
    nav a { color:white; margin:0 12px; text-decoration:none; font-weight:bold; }
    nav a:hover { text-decoration:underline; }
    section { padding:40px; max-width:900px; margin:auto; }
    h2 { color:#4a90e2; }
    .card { background:white; padding:20px; margin:20px 0; border-radius:8px; box-shadow:0 2px 6px rgba(0,0,0,0.1); }
    ul { padding-left:20px; }
    footer { background:#333; color:white; text-align:center; padding:15px; margin-top:30px; }
  </style>
</head>
<body>
  <header>
    <h1>Aditya's Portfolio</h1>
    <p>College Student • Backend Developer • Tech Enthusiast</p>
    <nav>
      <a href="#profile">Profile</a>
      <a href="#about">About</a>
      <a href="#skills">Skills</a>
      <a href="#projects">Projects</a>
      <a href="#contact">Contact</a>
    </nav>
  </header>

  <!-- Profile Section -->
  <section id="profile">
    <div class="card">
      <h2>Profile</h2>
      <p>Hello, I’m aditya —I’m a Backend Developer and AI enthusiast pursuing B.Tech in CSE (AI & ML), skilled in Python, Java, and Full Stack Development, with a passion for building real-world AI solutions.</p>
    </div>
  </section>

  <!-- About Section -->
  <section id="about">
    <div class="card">
      <h2>About Me</h2>
      <p>I am a Backend Developer skilled in Python, Java, and Full Stack Development, currently pursuing B.Tech in Computer Science Engineering (AI & ML). My experience includes hands-on internships focusing on Python applications, web development, and automation tools. I am passionate about problem-solving, building integrated AI systems, and improving real-world user experiences through stateful AI solutions and end-to-end workflow orchestration.</p>
    </div>
  </section>

  <!-- Skills Section -->
  <section id="skills">
    <div class="card">
      <h2>Technical Skills</h2>
      <ul>
        <li>Python — backend development, automation, and problem-solving</li>
        <li>Java — OOP concepts and application development</li>
        <li>HTML/CSS — responsive and structured web design</li>
        <li>JavaScript — interactive and dynamic web functionality</li>
      </ul>
    </div>

    <div class="card">
      <h2>Soft Skills</h2>
      <ul>
        <li>Clear communication of technical ideas</li>
        <li>Structured presentations and reports</li>
        <li>Methodical, detail‑oriented approach</li>
        <li>Originality and creativity in projects</li>
      </ul>
    </div>
  </section>

  <!-- Projects Section -->
  <section id="projects">
    <div class="card">
      <h2>Python Projects</h2>
      <ul>
        <li><strong>ATM Transaction System</strong> — Simulates deposits, withdrawals, and balance checks with secure PIN validation.</li>
        <li><strong>Calculator</strong> — Performs arithmetic operations with a simple interface.</li>
        <li><strong>Jarvis Voice Assistant</strong> — Voice‑controlled assistant that can open apps, search the web, and respond to commands.</li>
      </ul>
    </div>
  </section>

  <!-- Contact Section -->
  <section id="contact">
    <div class="card">
      <h2>Contact</h2>
      <p>Email: adityaverma1896@gmail.com</p>
      <p>Location: Jaipur, Rajasthan</p>
    </div>
  </section>

  <footer>
    <p>© 2025 aditya | Portfolio</p>
  </footer>
</body>
</html>
    """
    
if __name__=='__main__':
    app.run()
