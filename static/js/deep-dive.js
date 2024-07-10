document.addEventListener('DOMContentLoaded', function () {
    const taskId = document.getElementById('task-id').value;

    fetch(`/task-details/${taskId}`)
        .then(response => response.json())
        .then(data => {
            document.getElementById('task-description').textContent = data.description;

            const solutionEditor = CodeMirror.fromTextArea(document.getElementById('task-solution'), {
                lineNumbers: true,
                mode: 'python',
                theme: 'monokai',
                readOnly: true
            });
            solutionEditor.setValue(data.solution);
        });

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
                radio.wasChecked = false;
            }
        });
    });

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
        const options = questionContainer.querySelectorAll('.form-check-input[type="radio"]');
        options.forEach(option => {
            if (option.checked) {
                answer = option.value;
            }
        });
    } else if (questionContainer.querySelector('.form-check-input[type="checkbox"]')) {
        answer = [];
        const options = questionContainer.querySelectorAll('.form-check-input[type="checkbox"]');
        options.forEach(option => {
            if (option.checked) {
                answer.push(option.value);
            }
        });
    } else if (questionContainer.querySelector('input[type="text"]')) {
        answer = {};
        const inputs = questionContainer.querySelectorAll('input[type="text"]');
        inputs.forEach(input => {
            answer[input.name] = input.value;
        });
    } else {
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
        
        if (questionContainer.querySelector('input[type="text"]')) {
            const inputs = questionContainer.querySelectorAll('input[type="text"]');
            inputs.forEach(input => {
                const key = input.name.replace(/[{}]/g, '');
                const correctAnswers = data.correct_answers[key];
                if (correctAnswers.includes(input.value)) {
                    input.style.borderColor = 'green';
                } else {
                    input.style.borderColor = 'red';
                }
            });
        }
    })
    .catch((error) => {
        console.error('Error:', error);
    });
}

function resetSelection(questionContainer) {
    const radioOptions = questionContainer.querySelectorAll('.form-check-input[type="radio"]');
    radioOptions.forEach(option => {
        option.checked = false;
    });

    const checkboxOptions = questionContainer.querySelectorAll('.form-check-input[type="checkbox"]');
    checkboxOptions.forEach(option => {
        option.checked = false;
    });

    const textInputs = questionContainer.querySelectorAll('input[type="text"]');
    textInputs.forEach(input => {
        input.value = '';
        input.style.borderColor = '';
    });
}
