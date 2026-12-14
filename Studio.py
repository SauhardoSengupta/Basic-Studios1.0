from tkinter import *
from tkinter.filedialog import asksaveasfilename, askopenfilename
import subprocess
import sys

FILE_PATH = ''


def set_file_path(pth):
    global FILE_PATH
    FILE_PATH = pth


def OpenFile():
    path = askopenfilename(filetypes=[("Python Files", "*.py")])
    if not path:
        return

    with open(path, 'r', encoding='utf-8') as file:
        text = file.read()
    editor.delete("1.0", END)
    editor.insert("1.0", text)
    set_file_path(path)


def SaveAs():
    path = asksaveasfilename(defaultextension='.py',
                             filetypes=[('Python Files', '*.py')])
    if not path:
        return

    with open(path, 'w', encoding='utf-8') as file:
        file.write(editor.get('1.0', 'end-1c'))
    set_file_path(path)


def SaveFile():
    if FILE_PATH == '':
        SaveAs()
    else:
        with open(FILE_PATH, 'w', encoding='utf-8') as file:
            file.write(editor.get('1.0', 'end-1c'))


def run():
    if FILE_PATH == '':
        output.delete('1.0', END)
        output.insert('1.0', 'Please save your code first')
        return

    SaveFile()  # run se pehle latest code save karo

    result = subprocess.run([sys.executable, FILE_PATH],
                            capture_output=True, text=True)

    output.delete('1.0', END)
    output.insert(END, result.stdout)
    output.insert(END, result.stderr)


compiler = Tk()
compiler.title("Basic studios")

menu_bar = Menu(compiler)

file_menu = Menu(menu_bar, tearoff=0)
file_menu.add_command(label='Open', command=OpenFile)
file_menu.add_command(label='Save', command=SaveFile)
file_menu.add_command(label='Save as', command=SaveAs)
file_menu.add_command(label='Exit', command=compiler.destroy)
menu_bar.add_cascade(label='File', menu=file_menu)

run_bar = Menu(menu_bar, tearoff=0)
run_bar.add_command(label='Run', command=run)
menu_bar.add_cascade(label='Run', menu=run_bar)

compiler.config(menu=menu_bar)

editor = Text(font=('Comic Sans MS', 12), borderwidth=3)
editor.pack()

output = Text(height=10, borderwidth=4)
output.pack()

compiler.mainloop()