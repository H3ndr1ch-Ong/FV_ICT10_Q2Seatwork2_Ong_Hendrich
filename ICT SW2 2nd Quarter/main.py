from pyscript import document, display

def calculate_GWA(e):
    first_name = document.getElementById("firstName").value
    last_name = document.getElementById("lastName").value

    Science = float(document.getElementById("science").value)
    Math = float(document.getElementById("math").value)
    English = float(document.getElementById("english").value)
    Filipino = float(document.getElementById("orange").value)
    ICT = float(document.getElementById("ict").value)
    PE = float(document.getElementById("pe").value)
    subjects = ["Science", "Math", "English", "Filipino", "ICT", "PE"]
    # Weighted average calculation
    weighted_sum = (Science * 5 + Math * 5 + English * 5 + Filipino * 3 + ICT * 2 + PE * 1)
    total_units = 5 + 5 + 5 + 3 + 2 + 1  # or sum([5, 5, 5, 3, 2, 1])
    gwa = weighted_sum / total_units

    # Summary of grades
    summary = f"""{subjects[0]}: {Science:.0f}
    {subjects[1]}: {Math:.0f}
    {subjects[2]}: {English:.0f}
    {subjects[3]}: {Filipino:.0f}
    {subjects[4]}: {ICT:.0f}
    {subjects[5]}: {PE:.0f}
    """

    display(f'Name: {first_name} {last_name}', target="student_info")
    display(summary, target='summary')
    display(f'Your general weighted average is {gwa:.2f}', target='output')