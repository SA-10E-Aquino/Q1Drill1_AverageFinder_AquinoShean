from js import document

def check_average(event=None):
    # 1. Get the input values and convert to float
    score1 = float(document.getElementById("score1").value or 0)
    score2 = float(document.getElementById("score2").value or 0)

    # 2. Compute the average of the two scores
    average = (score1 + score2) / 2
    document.getElementById("average").innerText = f"{average:.2f}"

    # 3. Determine pass/fail depending on the result
    if average >= 75:
        document.getElementById("result").innerText = "🎉Congratulations, you passed!"
    else:
        document.getElementById("result").innerText = "⚠️Sorry, you failed."