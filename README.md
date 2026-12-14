# Basic Studios

A lightweight Python code editor with a built-in Run button, built from scratch using Python's `tkinter`. Write, save, and run your Python scripts in one small window, with the output shown right below your code.

![Basic Studios screenshot](screenshot.png)

> Replace `screenshot.png` with a real screenshot or GIF of the app. This is the single best way to make your project stand out.

## Features

- **Open** existing `.py` files
- **Save** and **Save As** with automatic `.py` extension
- **Run** your code with one click (auto-saves before running)
- **Output panel** that shows both program output and error messages
- **Cross-platform**: works on Windows, Linux, and macOS
- **No external dependencies**, only the Python standard library

## Requirements

- Python 3.8 or newer
- `tkinter` (included with most Python installations)

On some Linux distributions, tkinter must be installed separately:

```bash
sudo apt install python3-tk
```

## Getting Started

1. **Clone the repository**

   ```bash
   git clone https://github.com/your-username/your-repo.git
   cd your-repo
   ```

2. **Run the editor**

   ```bash
   python main.py
   ```

   Use `python3 main.py` on Linux/macOS. Replace `main.py` with your file's name.

## How to Use

| Action | How |
| --- | --- |
| Open a file | `File` → `Open` |
| Save your work | `File` → `Save` |
| Save under a new name | `File` → `Save as` |
| Run your code | `Run` → `Run` |
| Quit | `File` → `Exit` |

Results and errors appear in the output panel at the bottom of the window.

## How It Works

- **Editing:** a tkinter `Text` widget acts as the editor.
- **Files:** `tkinter.filedialog` handles opening and saving.
- **Running code:** `subprocess.run()` launches your script with the same Python interpreter (`sys.executable`) that runs the editor, capturing `stdout` and `stderr` to show in the output panel.

## Known Limitations

- No syntax highlighting yet
- No line numbers
- No support for programs that need keyboard input (`input()`)
- Long-running scripts will freeze the window until they finish

## Roadmap

- [ ] Syntax highlighting
- [ ] Line numbers
- [ ] Keyboard shortcuts (Ctrl+S, Ctrl+O, F5 to run)
- [ ] Dark mode
- [ ] Multiple tabs
- [ ] Run scripts in a separate thread so the UI never freezes

## Contributing

Suggestions and pull requests are welcome. If you find a bug or have an idea, please open an issue.

1. Fork the repository
2. Create a branch: `git checkout -b my-feature`
3. Commit your changes: `git commit -m "Add my feature"`
4. Push the branch: `git push origin my-feature`
5. Open a pull request

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.

## Author

Made by **Sauhardo Sengupta**. Feel free to connect on [LinkedIn](https://www.linkedin.com/in/sauhardo-sengupta-9969782a6/) or open an issue with feedback.
