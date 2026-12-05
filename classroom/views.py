from django.shortcuts import render

def student_list(request):

    students = [
        {
            'name': 'Anu',
            'grade': 'A',
            'passed': True
        },
        {
            'name': 'Roy',
            'grade': 'B',
            'passed': True
        },
        {
            'name': 'Zana',
            'grade': 'F',
            'passed': False
        }
    ]

    return render(request, 'students.html', {'students': students})