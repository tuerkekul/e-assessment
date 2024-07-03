from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/deep-dive.html')
def deep_dive():
    return render_template('deep-dive.html')

@app.route('/check-solution', methods=['POST'])
def check_solution():
    data = request.get_json()
    solution = data['solution']
    # TODO Hier sollte die Logik zur Überprüfung der Lösung implementiert werden
    is_correct = solution == "korrekte Antwort"  # Beispielüberprüfung
    return jsonify(correct=is_correct)

@app.route('/check-deep-dive-answer', methods=['POST'])
def check_deep_dive_answer():
    data = request.get_json()
    question_number = data['questionNumber']
    answer = data['answer']
    # Hier sollte die Logik zur Überprüfung der Antwort implementiert werden
    is_correct = answer == "korrekte Antwort"  # Beispielüberprüfung
    return jsonify(correct=is_correct)

if __name__ == '__main__':
    app.run(debug=True)
