# app.py

# 1. Import necessary components from the Flask library
from flask import Flask, jsonify, request
# Flask: The core web application framework.
# jsonify: Used to convert Python dictionaries/lists into JSON format for the API.
# request: Used to get data (like search keywords) from the URL.

# Initialize the Flask application
# IMPORTANT: Changed _name_ to __name__
app = Flask(__name__)


# 2. Define the sample data
# This is a Python list of dictionaries, which will be served as JSON.
internships = [
    {
        "id": 1,
        "title": "Junior Python Developer",
        "company": "TechCorp",
        "location": "Remote",
        "keywords": ["Flask", "API", "Beginner"]
    },
    {
        "id": 2,
        "title": "Data Science Intern",
        "company": "DataHub",
        "location": "New York",
        "keywords": ["Pandas", "Analysis", "SQL"]
    },
    {
        "id": 3,
        "title": "Full Stack Intern",
        "company": "WebSol",
        "location": "Chicago",
        "keywords": ["JavaScript", "Flask", "Front-end", "API"]
    },
    {
        "id": 4,
        "title": "Cloud Engineering Intern",
        "company": "AzureServices",
        "location": "Remote",
        "keywords": ["AWS", "Azure", "Cloud", "Beginner"]
    }
]


# 3. Define the main API Route and implement filtering
# The URL for this route will be http://127.0.0.1:5000/api/internships
@app.route('/api/internships', methods=['GET'])
def get_all_internships():
    # Attempt to get the value of the 'keyword' query parameter from the URL
    # Example: /api/internships?keyword=Flask
    keyword = request.args.get('keyword')

    if keyword:
        # If a keyword is provided, filter the list:
        # We check if the search keyword is present in the internship's 'keywords' list (case-insensitive check).
        filtered_list = [
            internship for internship in internships
            if keyword.lower() in [k.lower() for k in internship['keywords']]
        ]
        return jsonify(filtered_list) # Return the filtered results
    else:
        # If no keyword is provided, return the complete list
        return jsonify(internships)


# 4. Define the main run command
# This ensures the server starts when you run the file directly.
# IMPORTANT: Changed _name_ and _main_ to __name__ and __main__
if __name__ == '__main__':
    # The debug=True setting automatically reloads the server on code changes.
    app.run(debug=True)
