from flask import abort, render_template

from models import courses


def index():
    return render_template('index.html', courses=courses)


def course(course_id):
    # course_id is 1-based, matching the links in index.html
    if not 1 <= course_id <= len(courses):
        abort(404)
    return render_template('course.html', course=courses[course_id - 1])
