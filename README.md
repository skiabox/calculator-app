# 🧮 Calculator App

> A simple yet elegant CLI-based calculator built in Python that lets you perform continuous calculations with style!

![Python](https://img.shields.io/badge/Python-3.12+-blue?style=flat-square&logo=python)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

## ✨ Features

- ➕ **Addition** - Add numbers together
- ➖ **Subtraction** - Subtract numbers
- ✖️ **Multiplication** - Multiply numbers
- ➗ **Division** - Divide numbers
- 🔄 **Continuous Calculations** - Reuse your previous result for the next operation
- 🎨 **Beautiful ASCII Art Display** - Eye-catching calculator logo
- 🎯 **User-Friendly Interface** - Simple and intuitive command-line experience

## 🚀 Getting Started

### Prerequisites

- Python 3.12 or higher

### Installation

#### Option 1: Using `uv` (Recommended) ⚡

`uv` is an extremely fast Python package installer and resolver written in Rust. This project uses `uv` for dependency management.

1. **Install uv** (if not already installed)
   ```bash
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```
   Or using homebrew on macOS:
   ```bash
   brew install uv
   ```

2. **Clone and setup the project**
   ```bash
   git clone https://github.com/yourusername/calculator-app.git
   cd calculator-app
   ```

3. **Sync dependencies**
   ```bash
   uv sync
   ```

4. **Run the calculator**
   ```bash
   uv run python main.py
   ```

#### Option 2: Using `pip` (Traditional)

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/calculator-app.git
   cd calculator-app
   ```

2. **Install dependencies** (if any)
   ```bash
   pip install -r requirements.txt
   ```
   > Note: This project has no external dependencies

### 📦 About `uv`

`uv` is a fast, modern Python package installer that offers several advantages:

- ⚡ **Lightning-fast** - 10-100x faster than pip
- 🔒 **Reliable** - Deterministic dependency resolution with `uv.lock`
- 📝 **PEP-compliant** - Follows Python standards
- 🎯 **Easy to use** - Simple, intuitive commands

**Common `uv` commands:**
```bash
uv sync              # Install/sync dependencies from pyproject.toml
uv run python <file> # Run Python with the correct environment
uv add <package>     # Add a new dependency
uv lock              # Update uv.lock file
uv venv              # Create a virtual environment
```

The `uv.lock` file ensures reproducible installs across different machines and environments.

## 📝 Usage

Run the calculator:
```bash
python main.py
```

### How to Use

1. **Enter the first number** when prompted
2. **Choose an operation** from the available options:
   - `+` for Addition
   - `-` for Subtraction
   - `*` for Multiplication
   - `/` for Division
3. **Enter the second number**
4. **View your result** instantly
5. **Continue or restart**:
   - Type `y` to continue with the previous result
   - Type `n` to start a new calculation

### Example

```
 _____________________
|  _________________  |
| | Pythonista   0. | |  .----.  .----.  .----.  .----. 
| |_________________| | | |ADD | |SUB | |MULT| |DIV |
|  ___ ___ ___   ___  |
| | 7 | 8 | 9 | | + | |
| |___|___|___| |___| |

What is the first number?: 10
+
-
*
/
Pick an operation: +
What is the next number?: 5
10 + 5 = 15.0
Type 'y' to continue calculating with 15.0, or type 'n' to start a new calculation: y
```

## 🛠️ Project Structure

```
├── main.py          # Main calculator application
├── art.py           # ASCII art logo for the calculator
├── README.md        # This file
├── pyproject.toml   # Project configuration
└── uv.lock          # Dependency lock file
```

## 💡 How It Works

The calculator implements a simple state machine that:
1. Takes user input for numbers and operations
2. Performs the calculation using Python's basic arithmetic operators
3. Stores the result in memory for potential continued calculations
4. Loops back to accept new operations

All operations are defined in a dictionary that maps operator symbols to their corresponding functions.

## 🎓 Learning Concepts

This project demonstrates:
- ✅ Function definitions and organization
- ✅ Dictionary usage for operation mapping
- ✅ While loops and control flow
- ✅ User input handling and validation concepts
- ✅ Code organization and modularity

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs and issues
- Suggest new features or improvements
- Submit pull requests with enhancements

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🌟 Acknowledgments

Built as part of the 100 Days of Code: The Complete Python Pro Bootcamp by Dr. Angela Yu

---

<div align="center">

**Made with ❤️ by a Python enthusiast**

Give it a ⭐ if you find it helpful!

</div>

