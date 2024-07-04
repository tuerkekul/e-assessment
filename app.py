from flask import Flask, render_template, request, jsonify
import openai
import random

app = Flask(__name__)
openai.api_key = 'YOUR_OPENAI_API_KEY'

# Aufgaben und Lösung
tasks = {
    "task1": {
        "description": "Passe den Code an den Stellen mit einem Stern (*) an, sodass eine eingegebene Zahl bei *DeineTestzahl* nach mathematischem Verständnis in gerade und ungerade Zahlen eindeutig zugewiesen wird.",
        "code": "Zahl = *DeineTestzahl* \nif(****):\n print(\"Deine Zahl ist gerade:\", + Zahl)\nelif (****):\n print(\"Deine Zahl ist ungerade:\", + Zahl)\nelse:\n print(\"Fehler! Hast du eine Zahl eingegeben?\")",
        "solution": "Zahl = *DeineTestzahl* \nif(Zahl % 2 == 0):\n print(\"Deine Zahl ist gerade:\", + Zahl)\nelif (Zahl % 2 == 1):\n print(\"Deine Zahl ist ungerade:\", + Zahl)\nelse:\n print(\"Fehler! Hast du eine Zahl eingegeben?\")"
    },
    #Weitere Aufgaben
}

# Feedbackvorlagen
feedback_templates = {
    "task1": {
        "questions": [
            {
                "template": "Was bedeutet % (Modulo), wenn man den Kommentar weglässt?",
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
            #Weitere Feedbackfragen
        ]
    },
}

#Speicher
generated_feedback = {}

def check_code(task_id, user_code):
    task = tasks[task_id]
    response = openai.Completion.create(
        engine="text-davinci-003",
        prompt=f"Check if the following code solves the task correctly:\nTask: {task['description']}\nCode:\n{user_code}\nSolution:\n{task['solution']}\nAnswer only with 'Correct' or 'Incorrect'.",
        max_tokens=10
    )
    return response.choices[0].text.strip() == "Correct"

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
    return render_template('home.html')

@app.route('/deep-dive.html')
def deep_dive():
    return render_template('deep-dive.html')

@app.route('/check-solution', methods=['POST'])
def check_solution():
    data = request.get_json()
    task_id = data['task_id']
    solution = data['solution']
    is_correct = check_code(task_id, solution)
    return jsonify(correct=is_correct)

@app.route('/check-deep-dive-answer', methods=['POST'])
def check_deep_dive_answer():
    data = request.get_json()
    task_id = data['task_id']
    question_number = data['questionNumber']
    user_answer = data['answer']
    
    question_data = generated_feedback[task_id][question_number]
    correct_answer = question_data['answer']
    question_type = question_data['type']

    if question_type == "freitext":
        response = openai.Completion.create(
            engine="text-davinci-003",
            prompt=f"Evaluate the following answer for correctness:\nQuestion: {question_data['question']}\nAnswer: {user_answer}\nCorrect Answer: {correct_answer}\nRespond with 'Correct' or 'Incorrect'.",
            max_tokens=10
        )
        is_correct = response.choices[0].text.strip() == "Correct"
    else:
        is_correct = user_answer == correct_answer
    
    return jsonify(correct=is_correct)


if __name__ == '__main__':
    app.run(debug=True)
