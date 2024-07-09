import json

# Define the file path as a global constant
FEEDBACK_DATA_FILEPATH = "feedback_data.json"


def load_data():
    try:
        with open(FEEDBACK_DATA_FILEPATH, 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return {}


def save_data(data):
    with open(FEEDBACK_DATA_FILEPATH, 'w') as file:
        json.dump(data, file, indent=4)


def update_feedback(user_id, task_id, question_id, response, attempts, time_taken):
    data = load_data()

    # Ensure the user exists
    if user_id not in data:
        data[user_id] = {"Tasks": {}}

    # Ensure the task exists for the user
    if task_id not in data[user_id]["Tasks"]:
        data[user_id]["Tasks"][task_id] = {"Questions": []}

    # Update the task's time taken if provided
    if time_taken is not None:
        data[user_id]["Tasks"][task_id]["TimeTaken"] = time_taken

    # Find the question or add it if not found
    question_found = False
    for question in data[user_id]["Tasks"][task_id]["Questions"]:
        if question["QuestionID"] == question_id:
            question["Response"] = response
            question["Attempts"] = attempts
            question_found = True
            break

    if not question_found:
        data[user_id]["Tasks"][task_id]["Questions"].append({
            "QuestionID": question_id,
            "Response": response,
            "Attempts": attempts
        })

    # Save the updated data
    save_data(data)
