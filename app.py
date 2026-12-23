import os
from flask import Flask, render_template

app = Flask(__name__)

@app.context_processor
def index():
    nav_links = {
        "home": "HOME",
        "about": "ABOUT",
        "contact": "CONTACT",
        "courses": "COURSES",
        "login": "LOGIN",
    }
    footer_quick_links = {
        "home": "Home",
        "about": "About",
        "contact": "Contact",
        "courses": "Courses",
    }
    courses = [
        "Find Your Course",
        "Online Courses",
        "AI Courses",
        "Management Online Courses",
        "Digital & IT Online Courses",
        "Marketing Online Courses",
        "Business Online Courses",
        "Data Analytics Online Courses",
        "HR Online Courses",
        "Skill Sprints",
    ]
    return dict(
        nav_links=nav_links, footer_quick_links=footer_quick_links, courses=courses
    )


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/about")
def about():
    lists = ["Expert Instructors", "Hands-on Learning", "Flexible Learning Options"]
    return render_template("about.html", lists=lists)


@app.route("/contact")
def contact():
    return render_template("contact.html")


@app.route("/card")
def card():
    return render_template("card.html")

@app.route("/courses")
def courses():
    course_img = [
        "python.png",
        "javascript.png",
        "typescript.png",
        "java.png",
        "cnet.png",
        "cpp.png",
        "go.png",
        "rust.png",
        "swift.png",
        "kotlin.png",
        "laravel.png",
        "ruby.png",
        "web.png",
        "react.png",
        "sql.png",
        "api.png",
        "devops.png",
        "cyber.png",
        "dsa.png",
        "machine.png",
    ]
    course_alts = [
        "Python programming language logo and code icon",
        "JavaScript programming language logo and web script icon",
        "TypeScript logo representing typed JavaScript development",
        "Java programming language coffee cup emblem",
        "C Sharp and .NET framework development icon",
        "C++ systems programming language emblem",
        "Go programming language gopher and text logo",
        "Rust programming language gear emblem",
        "Swift programming language bird icon for iOS development",
        "Kotlin programming language geometric logo for Android",
        "PHP and Laravel web development framework icon",
        "Ruby on Rails gem and web framework logo",
        "Full-stack web development browser and server illustration",
        "React atomic logo for modern frontend interfaces",
        "Relational database cylinders and SQL query icon",
        "Connected nodes representing API design and microservices",
        "Cloud infrastructure and DevOps automation diagram",
        "Digital padlock and shield representing cybersecurity",
        "Binary tree and flowchart representing data structures and algorithms",
        "Neural network brain icon representing AI and machine learning",
    ]

    course_titles = [
        "Python Programming",
        "JavaScript Mastery",
        "TypeScript Development",
        "Java Programming",
        "C# & .NET Development",
        "C++ Systems Programming",
        "Go (Golang) Programming",
        "Rust Programming",
        "Swift & iOS Development",
        "Kotlin & Android Development",
        "PHP & Laravel Development",
        "Ruby on Rails",
        "Full-Stack Web Development",
        "React & Modern Frontend",
        "Database Management & SQL",
        "API Design & Microservices",
        "DevOps & Cloud Engineering",
        "Cybersecurity Fundamentals",
        "Data Structures & Algorithms",
        "AI & Machine Learning",
    ]
    course_paragraphs = [
        "Build powerful applications with Python.",
        "Create dynamic, interactive experiences for the web.",
        "Write safer, scalable code for large web apps.",
        "Build reliable, enterprise-grade software systems.",
        "Create cross-platform apps, games, and web services.",
        "Write high-performance code for games and hardware.",
        "Build fast, concurrent backend services with ease.",
        "Develop memory-safe, blazing-fast system software.",
        "Craft sleek, native apps for iPhone and iPad.",
        "Build modern, responsive mobile apps for Android.",
        "Power dynamic websites and custom web platforms.",
        "Launch full-featured web applications at record speed.",
        "Create responsive websites from front to back.",
        "Design fast, component-driven user interfaces.",
        "Store, query, and organize complex data systems.",
        "Connect services smoothly with fast, scalable APIs.",
        "Deploy, automate, and scale apps in the cloud.",
        "Protect software and networks from modern threats.",
        "Solve tough coding problems and ace technical interviews.",
        "Train intelligent models that learn from real data.",
    ]
    return render_template(
        "courses.html",
        course_img=course_img,
        course_titles=course_titles,
        course_paragraphs=course_paragraphs,
        course_alts=course_alts,
    )

@app.route("/login")
def login():
    return render_template("login.html")


@app.route("/register")
def register():
    return render_template("register.html")


if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port, debug=False)