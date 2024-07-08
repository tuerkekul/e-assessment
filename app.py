from flask import Flask, render_template, request, jsonify
import openai
import random
import sys
import io
import re

app = Flask(__name__)
openai.api_key = '***REMOVED***'  

# Aufgaben und Lösung
tasks = {
    "task1": {
        "description": "Passe den Code an den Stellen mit einem Stern (*) an, sodass eine eingegebene Zahl bei *DeineTestzahl* nach mathematischem Verständnis in gerade und ungerade Zahlen eindeutig zugewiesen wird.",
        "code": "Zahl = *DeineTestzahl* \nif(****):\n print(\"Deine Zahl ist gerade:\", + Zahl)\nelif (****):\n print(\"Deine Zahl ist ungerade:\", + Zahl)\nelse:\n print(\"Fehler! Hast du eine Zahl eingegeben?\")",
        "solution": "Zahl = *DeineTestzahl*\nif(Zahl % 2 == 0):\n print(\"Deine Zahl ist gerade:\", + Zahl)\nelif (Zahl % 2 == 1):\n print(\"Deine Zahl ist ungerade:\", + Zahl)\nelse:\n print(\"Fehler! Hast du eine Zahl eingegeben?\")"
    },
    # Weitere Aufgaben
}

# Feedbackvorlagen
feedback_templates = {
    "task1": {
        "questions": [
            {
                "template": "Was bedeutet % (Modulo)?",
                "type": "single_choice",
                "correct_answer": "Rest einer Division",
                "wrong_answers": ["Division", "Multiplikation", "Potenzierung", "Subtraktion", "Addition", "Exponentiation", "Quotient"]
            },
            {
                "template": "Was passiert, wenn in der ersten if Abfrage ({V1} % {V2} == {V3}) und in der elif Abfrage ({V1} % {V3} == {V2}) steht?",
                "type": "freitext",
                "answer": "Der Code bleibt funktional gleich, da die Bedingungen lediglich vertauscht werden. if prüft auf ungerade Zahlen und elif auf gerade Zahlen.",
                "variables": {
                    "V1": ["Zahl", "Nummer", "Wert"],
                    "V2": ["1", "3", "5"],
                    "V3": ["0", "2", "4"]
                }
            },
            # Weitere Feedbackfragen
        ]
    },
}

# Speicher
generated_feedback = {}

def extract_number_from_code(user_code):
    match = re.search(r'Zahl\s*=\s*(\d+)', user_code)
    if match:
        return match.group(1)
    return None

def check_code(task_id, user_code):
    task = tasks[task_id]
    if "*DeineTestzahl*" in task["solution"]:
        user_number = extract_number_from_code(user_code)
        if user_number is None:
            return False
        user_solution = task["solution"].replace("*DeineTestzahl*", user_number)
    else:
        user_solution = task["solution"]

    # API zur Überprüfung des Codes verwenden
    response = openai.ChatCompletion.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": f"Check if the following code solves the task correctly:\nTask: {task['description']}\nCode:\n{user_code}\nSolution:\n{user_solution}\nAnswer only with 'Correct' or 'Incorrect'."}
        ]
    )

    is_correct = response['choices'][0]['message']['content'].strip().lower() == "correct"

    # Output des Benutzer-Codes und des erwarteten Outputs vergleichen
    expected_output = run_code({"code": user_solution})["output"]
    user_output = run_code({"code": user_code})["output"]

    # Output Vergleich einbeziehen
    return is_correct and (user_output.strip() == expected_output.strip())



def get_feedback(task_id, user_code):
    task = tasks[task_id]
    if "*DeineTestzahl*" in user_code:
        user_number = extract_number_from_code(user_code)
        if user_number is None:
            user_number = "eine Zahl"  # Platzhalter, falls keine Zahl extrahiert werden kann
        user_code = user_code.replace("*DeineTestzahl*", user_number)

    response = openai.ChatCompletion.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "You are a helpful assistant. Answer in German. Give short feedback answers. Don't be too strict with the feedback, the target group is students. Answer with text only and without code blocks."},
            {"role": "user", "content": f"Provide feedback on the following code:\nTask: {task['description']}\nCode:\n{user_code}"}
        ]
    )
    return response['choices'][0]['message']['content'].strip()

def replace_variables(template, variables):
    for var, values in variables.items():
        value = random.choice(values)
        template = template.replace(f"{{{var}}}", value)
    return template

def generate_feedback_questions(task_id):
    template = feedback_templates.get(task_id, {})
    questions = template.get("questions", [])
    generated_questions = []
    for index, question in enumerate(questions):
        question_text = question["template"]
        if "variables" in question:
            question_text = replace_variables(question_text, question["variables"])
        if question["type"] == "single_choice":
            correct_answer = question["correct_answer"]
            wrong_answers = random.sample(question["wrong_answers"], 3)
            all_answers = wrong_answers + [correct_answer]
            random.shuffle(all_answers)
            generated_questions.append({
                "question": question_text,
                "type": question["type"],
                "options": all_answers,
                "correct_answer": correct_answer  # Speichern der korrekten Antwort
            })
        elif question["type"] == "freitext":
            generated_questions.append({
                "question": question_text,
                "type": question["type"],
                "answer": question["answer"]
            })
    generated_feedback[task_id] = generated_questions  # Speichern der generierten Fragen und Antworten
    return generated_questions

@app.route('/')
def home():
    task_id = "task1"  # Beispielhaft eine feste Aufgabe auswählen
    task = tasks[task_id]
    return render_template('home.html', task=task['description'], code=task['code'], task_id=task_id)

@app.route('/deep-dive.html')
def deep_dive():
    task_id = "task1"  # Beispielhaft eine feste Aufgabe auswählen
    questions = generate_feedback_questions(task_id)
    return render_template('deep-dive.html', questions=questions, task_id=task_id)

@app.route('/check-solution', methods=['POST'])
def check_solution():
    data = request.get_json()
    task_id = data['task_id']
    solution = data['solution']
    is_correct = check_code(task_id, solution)
    feedback = get_feedback(task_id, solution)
    return jsonify(correct=is_correct, feedback=feedback)

@app.route('/check-deep-dive-answer', methods=['POST'])
def check_deep_dive_answer():
    data = request.get_json()
    task_id = data['task_id']
    question_number = data['question_index']
    user_answer = data['answer']
    
    question_data = generated_feedback[task_id][question_number]
    correct_answer = question_data.get('correct_answer')
    question_type = question_data['type']

    if question_type == "freitext":
        response = openai.ChatCompletion.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": f"Evaluate the following answer for correctness:\nQuestion: {question_data['question']}\nAnswer: {user_answer}\nCorrect Answer: {correct_answer}\nRespond with 'Correct' or 'Incorrect'."}
            ]
        )
        is_correct = response['choices'][0]['message']['content'].strip() == "Correct"
    elif question_type == "single_choice":
        is_correct = user_answer == correct_answer
    elif question_type == "multiple_choice":
        # Multiple-Choice: Überprüfen, ob ausschließlich alle richtigen Antworten gewählt wurden
        correct_answers = set(question_data['correct_answer'])
        user_answers = set(user_answer)
        is_correct = user_answers == correct_answers
    
    return jsonify(correct=is_correct)

@app.route('/run-code', methods=['POST'])
def run_code(data=None):
    if data is None:
        data = request.get_json()
    code = data['code']
    try:
        old_stdout = sys.stdout
        redirected_output = sys.stdout = io.StringIO()
        exec(code, {})
        sys.stdout = old_stdout
        return {"output": redirected_output.getvalue()}
    except Exception as e:
        return {"output": str(e)}

if __name__ == '__main__':
    app.run(debug=True)
