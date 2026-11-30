import unittest
import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from app import app

class AppTestCase(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_index(self):
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Welcome to the Course Explainer', response.data)

    def test_index_lists_course_titles_with_links(self):
        html = self.app.get('/').data
        self.assertNotIn(b'>Course 1<', html)
        self.assertIn(b'<a href="/course/1">Introduction to Python</a>', html)
        self.assertIn(b'<a href="/course/4">Go Programming Fundamentals</a>', html)
        self.assertEqual(self.app.get('/course/4').status_code, 200)

    def test_course(self):
        response = self.app.get('/course/1')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Course Details', response.data)

    def test_no_stray_placeholder_or_css_text(self):
        for url in ('/', '/course/1'):
            html = self.app.get(url).data
            self.assertNotIn(b'...existing code...', html)
            self.assertNotIn(b'/* reset basics */', html)

if __name__ == '__main__':
    unittest.main()