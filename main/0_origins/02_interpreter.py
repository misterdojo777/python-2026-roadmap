"""
02_interpreter.py - Understanding how Python runs your code.

Python is an interpreted language. This means your code is translated
and executed line-by-line by the Python Interpreter, rather than being
compiled into machine code all at once like C++ or Rust.
"""

import sys
import time
import dis

def explain_repl():
    print("\n--- 1. The REPL (Read-Eval-Print Loop) ---")
    print("When you type 'python' in your terminal without a file, you enter the REPL.")
    print("It reads your input, evaluates it, prints the result, and loops back.")
    print("\nExample of what happens in a REPL:")
    print(">>> 2 + 2")
    print(4)
    print(">>> print('Hello')")
    print("Hello")

def explain_script_execution():
    print("\n--- 2. Script Execution ---")
    print(f"Right now, you are running this file: {sys.argv[0]}")
    print("The interpreter reads the entire file and executes it from top to bottom.")
    print("Unlike the REPL, it doesn't automatically print results unless you use print().")

def explain_bytecode():
    print("\n--- 3. Bytecode & Compilation ---")
    print("Python actually compiles your code into 'bytecode' before running it.")
    print("This bytecode is a lower-level set of instructions for the Python Virtual Machine (PVM).")
    print("You might see these stored in '__pycache__' folders as .pyc files.")
    
    print("\nLet's see the bytecode for a simple function:")
    
    def add(a, b):
        return a + b
        
    # Disassemble the function to show bytecode
    dis.dis(add)
    print("\n(The output above is the actual bytecode instructions!)")

def main():
    print("🐍 Welcome to the Python Interpreter Demo 🐍")
    time.sleep(0.5)
    
    explain_repl()
    time.sleep(0.5)
    
    explain_script_execution()
    time.sleep(0.5)
    
    explain_bytecode()
    
    print("\n--- Summary ---")
    print("1. REPL: Great for quick experiments.")
    print("2. Scripts: How we build actual programs.")
    print("3. Bytecode: The intermediate step Python uses for efficiency.")

if __name__ == "__main__":
    main()