from flask import Flask, render_template, send_from_directory, url_for
from flask_uploads import UploadSet, IMAGES, configure_uploads
from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed, FileRequired
from wtforms import SubmitField

# Create the app
app = Flask(__name__)
app.config['SECRET_KEY'] = 'vcqeweweeb87mn4b'
app.config['UPLOADED_PHOTOS_DEST'] = 'uploads'

photos = UploadSet('photos', IMAGES)
configure_uploads(app, photos)


class UploadForm(FlaskForm):
    photo = FileField(
        validators = [
            FileAllowed(photos, "Only images are allowed"),
            FileRequired("Fild field should not be empty")
        ]
    )
    submit = SubmitField('upload')


@app.route('/uploads/<filename>')
def get_file(filename):
    return send_from_directory(app.config['UPLOADED_PHOTOS_DEST'], filename)

# Define a route
@app.route('/', methods = ['GET', 'POST'])
def upload_image():
    form = UploadForm()
    if form.validate_on_submit():
        filename = photos.save(form.photo.data)
        file_url = url_for('get_file', filename = filename)
    else:
        file_url = None
    return render_template('daddy.html', form = form, file_url = file_url)

# @app.route('/')
# def home():
#     return render_template('index.html', title='Home Page')

@app.route("/about")
def about():
    return "This is the about page"


# Run the app
if __name__ == "__main__":
    app.run(debug=True)