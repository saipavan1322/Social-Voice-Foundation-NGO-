from flask import Flask, render_template, request, redirect, flash

app = Flask(__name__)

@app.route('/')
def homepage():
    return render_template("index.html")  # This loads templates/index.html

@app.route('/about')
def about():
    return render_template("about.html")  # This loads templates/about.html

@app.route('/causes')
def causes():
    return render_template("our-causes.html")  # This loads templates/causes.html

@app.route('/single-cause')
def single_cause():
    return render_template("single-cause.html")


@app.route('/single-blog')
def single_blog():
    return render_template("single-blog.html")

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')

        # Do whatever you need: Save to DB, send email, etc.
        print("Form Submitted:")
        print(f"Name: {name}, Email: {email}, Message: {message}")

        return render_template('contact.html', success=True)

    return render_template('contact.html')

@app.route('/gallery/photos')
def photo_gallery():
    return render_template("photo-gallery.html")

@app.route('/gallery/videos')
def video_gallery():
    return render_template("video-gallery.html")

@app.route('/testimonials')
def testimonials():
    return render_template("testimonial.html")

@app.route('/blog')
def blog(): 
    return render_template("blog.html")

@app.route('/faq')
def faq():
    return render_template("faq.html")

@app.route("/donate")
def donate():
    return "<h1>Donate Page Coming Soon!</h1>"

@app.route("/signin")
def signin():
    return "<h1>Sign In Page Coming Soon!</h1>"

if __name__ == "__main__":
    app.run(debug=True)
