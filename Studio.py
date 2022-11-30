from tkinter import *
from tkinter.filedialog import asksaveasfilename, askopenfilename, SaveFileDialog
import subprocess

FILE_PATH = ''
FILE_EXTENSION = ''


def set_file_path(pth):
    global FILE_PATH
    FILE_PATH = pth


def set_file_ext(pth):
    global FILE_EXTENSION
    FILE_EXTENSION = pth


def OpenFile():
    path = askopenfilename(filetypes=[("Python Files", "*.py")])

    with open(path, 'r') as file:
        code = file.read()
        editor.delete("1.0", END)
        editor.insert("1.0", code)
    set_file_path(path + '.py')


def run():
    if FILE_PATH == '':
        # save_prompt = Toplevel()
        # text = Label(save_prompt, text='Please save your code')
        # text.pack()
        code.insert('1.0', 'Please Save Your Code')
        return

    result = subprocess.run(['python', FILE_PATH],
                            capture_output=True, text=True)

    code.insert('1.0', result.stdout)
    code.insert('1.0', result.stderr)


def SaveAs():
    path = asksaveasfilename(filetypes=[('Python Files', '*.py')])

    with open(path, 'w') as file:
        code = editor.get('1.0', END)
        file.write(code)
        file.close()
        set_file_path(path + '.py')


def SaveFile():
    if (FILE_PATH == ''):
        print('file does not exist')
    else:
        with open(FILE_PATH, 'w') as file:
            code = editor.get('1.0', END)
            file.write(code)
            file.close()


compiler = Tk()
compiler.title("Basic studios")


menu_bar = Menu(compiler)

File = Menu(menu_bar, tearoff=0)
File.add_command(label='Open', command=OpenFile)
File.add_command(label='Save', command=SaveFile)
File.add_command(label='Save as', command=SaveAs)
File.add_command(label='Exit', command=exit)

menu_bar.add_cascade(label='File', menu=File)

run_bar = Menu(menu_bar, tearoff=0)
run_bar.add_command(label='Run', command=run)
menu_bar.add_cascade(label='Run', menu=run_bar)

compiler.config(menu=menu_bar)

editor = Text(font='comic-sans', borderwidth=3)
editor.pack()


code = Text(height=10, borderwidth=4)
code.pack()
compiler.mainloop()
