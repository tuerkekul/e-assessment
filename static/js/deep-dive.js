document.addEventListener('DOMContentLoaded', function () {
    // Fetch the task details and solution
    const taskId = document.getElementById('task-id').value;

    fetch(`/task-details/${taskId}`)
        .then(response => response.json())
        .then(data => {
            document.getElementById('task-description').textContent = data.description;

            const solutionEditor = CodeMirror.fromTextArea(document.getElementById('task-solution'), {
                lineNumbers: true,
                mode: 'python',
                theme: 'monokai',
                readOnly: true // Set the editor to read-only
            });
            solutionEditor.setValue(data.solution);
        });

    // Handle radio button deselection
    document.querySelectorAll('.form-check-input[type="radio"]').forEach(function (radio) {
        radio.addEventListener('mousedown', function (event) {
            if (radio.checked) {
                radio.wasChecked = true;
            } else {
                radio.wasChecked = false;
            }
        });

        radio.addEventListener('click', function (event) {
            if (radio.wasChecked) {
                radio.checked = false;
                radio.wasChecked = false; // Reset the state
            }
        });
    });

    // Handle question submission
    document.querySelectorAll('.question-container').forEach(function (container, index) {
        container.querySelector('button').addEventListener('click', function () {
            submitAnswer(index);
        });
    });
});

function submitAnswer(index) {
    let answer;
    const questionContainer = document.querySelectorAll('.question-container')[index];
    const feedback = document.getElementById(`feedback${index + 1}`);
    
    if (questionContainer.querySelector('.form-check-input[type="radio"]')) {
        // Handle single choice questions
        const options = questionContainer.querySelectorAll('.form-check-input[type="radio"]');
        options.forEach(option => {
            if (option.checked) {
                answer = option.value;
            }
        });
    } else if (questionContainer.querySelector('.form-check-input[type="checkbox"]')) {
        // Handle multiple choice questions
        answer = [];
        const options = questionContainer.querySelectorAll('.form-check-input[type="checkbox"]');
        options.forEach(option => {
            if (option.checked) {
                answer.push(option.value);
            }
        });
    } else if (questionContainer.querySelector('input[type="text"]')) {
        // Handle cloze questions
        answer = {};
        const inputs = questionContainer.querySelectorAll('input[type="text"]');
        inputs.forEach(input => {
            answer[input.name] = input.value;
        });
    } else {
        // Handle free text questions
        answer = questionContainer.querySelector('input[type="text"]').value;
    }

    const taskId = document.getElementById('task-id').value;

    fetch('/check-deep-dive-answer', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            task_id: taskId,
            question_index: index,
            answer: answer,
        }),
    })
    .then(response => response.json())
    .then(data => {
        feedback.textContent = data.correct ? 'Richtig!' : 'Falsch, probiere es erneut!';
        // Don't reset the inputs if the answer is incorrect
        if (data.correct) {
            resetSelection(questionContainer);
        }
    })
    .catch((error) => {
        console.error('Error:', error);
    });
}

function resetSelection(questionContainer) {
    // Reset radio buttons
    const radioOptions = questionContainer.querySelectorAll('.form-check-input[type="radio"]');
    radioOptions.forEach(option => {
        option.checked = false;
    });

    // Reset checkboxes
    const checkboxOptions = questionContainer.querySelectorAll('.form-check-input[type="checkbox"]');
    checkboxOptions.forEach(option => {
        option.checked = false;
    });

    // Reset text input
    const textInputs = questionContainer.querySelectorAll('input[type="text"]');
    textInputs.forEach(input => {
        input.value = '';
    });
}
