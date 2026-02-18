note:str = "Type annotations is not required, But often recommended in large projects"
reminder:str = "annotations"
print(f"The note length is {note.__len__()}")
print(f"Index of the first occurrence of the reminder is {note.find(reminder)}")
print(f"The number of times the reminder appeared is {note.count(reminder)}")
print(note.upper())
print(note.lower())
print(note.replace(reminder, "hint"))
print(f"The last letter of the note is '{note[-1]}'")