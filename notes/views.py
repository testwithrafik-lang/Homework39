from django.shortcuts import render

def home(request):
    notes_list = [
        {'title': 'Note 1', 'content': 'This is note 1'},
        {'title': 'Note 2', 'content': 'This is note 2'},
        {'title': 'Note 3', 'content': 'This is note 3'},
    ]
    return render(request, 'notes/home.html', {'notes': notes_list})
