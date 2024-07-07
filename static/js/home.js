document.addEventListener("DOMContentLoaded", function() {
    var editor = CodeMirror.fromTextArea(document.getElementById('solution'), {
        lineNumbers: true,
        mode: 'python',
        theme: 'monokai',
        indentUnit: 4,
        tabMode: 'shift',
    });

    document.getElementById('submit-button').addEventListener('click', function() {
        var solution = editor.getValue();
        var taskId = document.getElementById('task-id').value;
        fetch('/check-solution', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ task_id: taskId, solution: solution }),
        })
        .then(response => response.json())
        .then(data => {
            if (data.correct) {
                document.getElementById('feedback').textContent = 'Korrekt!';
                document.getElementById('feedback').classList.add('text-success');
                document.getElementById('feedback').classList.remove('text-danger');
                document.getElementById('deep-dive-button').classList.remove('hidden');
            } else {
                document.getElementById('feedback').textContent = 'Falsch, bitte versuchen Sie es erneut.';
                document.getElementById('feedback').classList.add('text-danger');
                document.getElementById('feedback').classList.remove('text-success');
            }
            document.getElementById('written-feedback').textContent = data.feedback;

            // API Feedback anzeigen
            var apiFeedback = document.getElementById('api-feedback');
            apiFeedback.textContent = data.feedback;
            apiFeedback.style.display = 'block';
        });
    });

    document.getElementById('run-button').addEventListener('click', function() {
        var code = editor.getValue();
        fetch('/run-code', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ code: code }),
        })
        .then(response => response.json())
        .then(data => {
            var output = document.getElementById('output');
            output.textContent = data.output;
            output.style.display = 'block';
        });
    });

    document.getElementById('reset-button').addEventListener('click', function() {
        var originalCode = document.querySelector('textarea[name="solution"]').textContent;
        editor.setValue(originalCode);
        document.getElementById('output').style.display = 'none';
        document.getElementById('api-feedback').style.display = 'none'; // API Feedback ausblenden
    });

    document.getElementById('run-button').addEventListener('click', async () => {
    const solution = document.getElementById('solution').value;

    try {
        const response = await fetch('/api/run_code', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ code: solution }),
        });

        if (!response.ok) {
            throw new Error('Network response was not ok');
        }

        const result = await response.json();
        document.getElementById('output').innerText = result.output;
    } catch (error) {
        console.error('Error:', error);
        document.getElementById('feedback').innerText = 'Error: ' + error.message;
    }
});

});
