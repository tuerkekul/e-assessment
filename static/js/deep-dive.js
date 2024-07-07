function submitAnswer(questionNumber) {
    var answer = document.getElementById('answer' + questionNumber).value;
    var taskId = "task1";  // Beispielhaft eine feste Aufgabe auswählen
    fetch('/check-deep-dive-answer', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ task_id: taskId, questionNumber: questionNumber, answer: answer }),
    })
    .then(response => response.json())
    .then(data => {
        var feedbackElement = document.getElementById('feedback' + questionNumber);
        feedbackElement.textContent = data.correct ? 'Korrekt!' : 'Falsch, bitte versuchen Sie es erneut.';
        if (data.correct) {
            feedbackElement.classList.add('text-success');
            feedbackElement.classList.remove('text-danger');
        } else {
            feedbackElement.classList.add('text-danger');
            feedbackElement.classList.remove('text-success');
        }
    });
}
