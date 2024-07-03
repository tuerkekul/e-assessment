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
        fetch('/check-solution', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ solution: solution }),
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
        });
    });
});
