from pyscript import document

def compute_average(event):
    score1_el = document.getElementById("score1")
    score2_el = document.getElementById("score2")
    average_el = document.getElementById("Average")
    result_el = document.getElementById("result")

    if None in (score1_el, score2_el, average_el, result_el):
        print("Error: One or more elements not found!")
        return

    try:
        score1 = float(score1_el.value)
        score2 = float(score2_el.value)
    except Exception as e:
        average_el.innerText = "Invalid input"
        result_el.innerText = ""
        return

    average = (score1 + score2) / 2
    result = "Yes" if average >= 75 else "No"

    average_el.innerText = str(round(average, 2))
    result_el.innerText = result

    #Hi maam, I used chatgpt to help me with this part of the script cause I kept getting this error when trying to compute for the average,
    #Traceback (most recent call last):File "<exec>", line 58, in compute_average AttributeError: 'NoneType' object has no attribute 'innerText'
    