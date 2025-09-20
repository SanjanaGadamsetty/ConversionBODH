import tkinter as tk
from tkinter import ttk, messagebox
import random

class NumberConversionApp:
    def __init__(self, root):
        self.root = root
        self.root.title("NUMBER BASE CONVERTER")
        self.root.geometry("800x600")
        self.root.resizable(True, True)
        self.root.configure(bg='#0A0A14')  # Dark blue-black background
        
        # Set the icon (if available)
        try:
            self.root.iconbitmap("icon.ico")  # You can add an icon file if desired
        except:
            pass
        
        # Configure style with tech theme
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # Configure colors for tech theme
        self.style.configure('TFrame', background='#0A0A14')
        self.style.configure('TLabel', background='#0A0A14', foreground='#00FFFF', font=('Consolas', 11))
        self.style.configure('Title.TLabel', font=('Orbitron', 18, 'bold'), foreground='#00FFAA')
        self.style.configure('TButton', font=('Consolas', 11))
        self.style.configure('TCombobox', font=('Consolas', 11))
        
        # Create a canvas for background patterns with tech elements
        self.canvas = tk.Canvas(root, bg='#0A0A14', highlightthickness=0)
        self.canvas.pack(fill=tk.BOTH, expand=True)
        
        # Create main frame on top of canvas with a tech border
        self.main_frame = tk.Frame(self.canvas, bg='#121220', bd=2, relief=tk.RIDGE)
        self.main_frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER, relwidth=0.85, relheight=0.85)
        
        # Add a glowing border effect
        self.border_frame = tk.Frame(self.main_frame, bg='#121220', bd=2, 
                                    highlightbackground='#00FFFF', highlightcolor='#00FFFF', 
                                    highlightthickness=1, relief=tk.FLAT)
        self.border_frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER, relwidth=0.95, relheight=0.95)
        
        # Title with tech font
        title_label = tk.Label(self.border_frame, text="NUMBER BASE CONVERTER", 
                              bg='#121220', fg='#00FFAA', font=('Orbitron', 18, 'bold'))
        title_label.place(relx=0.5, rely=0.08, anchor=tk.CENTER)
        
        # Conversion type selection
        tk.Label(self.border_frame, text="SELECT CONVERSION TYPE:", 
                bg='#121220', fg='#00FFFF', font=('Consolas', 12, 'bold')).place(relx=0.3, rely=0.18, anchor=tk.E)
        
        self.conversion_var = tk.StringVar()
        self.conversion_options = [
            "Binary to Decimal",
            "Binary to Octal",
            "Binary to Hexadecimal",
            "Decimal to Binary",
            "Decimal to Octal",
            "Decimal to Hexadecimal",
            "Octal to Binary",
            "Octal to Decimal",
            "Octal to Hexadecimal",
            "Hexadecimal to Binary",
            "Hexadecimal to Decimal",
            "Hexadecimal to Octal"
        ]
        
        # Custom styled combobox
        self.conversion_combo = ttk.Combobox(self.border_frame, textvariable=self.conversion_var, 
                                            values=self.conversion_options, state="readonly",
                                            height=15, width=25, font=('Consolas', 11))
        self.conversion_combo.place(relx=0.32, rely=0.18, anchor=tk.W, width=250)
        self.conversion_combo.current(0)
        self.conversion_combo.bind('<<ComboboxSelected>>', self.update_background_and_label)
        
        # Input field
        self.input_label = tk.Label(self.border_frame, text="BINARY NUMBER:", 
                                   bg='#121220', fg='#00FFFF', font=('Consolas', 11))
        self.input_label.place(relx=0.3, rely=0.28, anchor=tk.E)
        
        self.input_var = tk.StringVar()
        self.input_entry = tk.Entry(self.border_frame, textvariable=self.input_var, 
                                   font=('Consolas', 11), bg='#1E1E2E', fg='#00FFAA',
                                   insertbackground='#00FFAA', relief=tk.FLAT)
        self.input_entry.place(relx=0.32, rely=0.28, anchor=tk.W, width=250, height=30)
        self.input_entry.bind('<KeyRelease>', self.convert)
        
        # Result field
        tk.Label(self.border_frame, text="RESULT:", 
                bg='#121220', fg='#00FFFF', font=('Consolas', 11)).place(relx=0.3, rely=0.38, anchor=tk.E)
        
        self.result_var = tk.StringVar()
        self.result_entry = tk.Entry(self.border_frame, textvariable=self.result_var, 
                            state="readonly", font=('Consolas', 12, 'bold'),
                            bg='#1E1E2E', fg='#000000', relief=tk.FLAT)  # Changed fg to #000000 (black)
        self.result_entry.place(relx=0.32, rely=0.38, anchor=tk.W, width=250, height=30)
        
        # Convert button with neon effect
        self.convert_button = tk.Button(self.border_frame, text="CONVERT", command=self.convert,
                                       bg='#0A0A14', fg='#00FFAA', font=('Consolas', 12, 'bold'),
                                       relief=tk.FLAT, bd=0, padx=20, pady=8,
                                       activebackground='#121220', activeforeground='#00FFFF')
        self.convert_button.place(relx=0.4, rely=0.5, anchor=tk.CENTER, width=120, height=40)
        
        # Add a glowing effect to the button
        self.convert_button.bind("<Enter>", lambda e: self.convert_button.config(bg='#00FFAA', fg='#0A0A14'))
        self.convert_button.bind("<Leave>", lambda e: self.convert_button.config(bg='#0A0A14', fg='#00FFAA'))
        
        # Clear button with neon effect
        self.clear_button = tk.Button(self.border_frame, text="CLEAR", command=self.clear,
                                     bg='#0A0A14', fg='#FF00FF', font=('Consolas', 12),
                                     relief=tk.FLAT, bd=0, padx=20, pady=8,
                                     activebackground='#121220', activeforeground='#FF77FF')
        self.clear_button.place(relx=0.6, rely=0.5, anchor=tk.CENTER, width=120, height=40)
        
        # Add a glowing effect to the button
        self.clear_button.bind("<Enter>", lambda e: self.clear_button.config(bg='#FF00FF', fg='#0A0A14'))
        self.clear_button.bind("<Leave>", lambda e: self.clear_button.config(bg='#0A0A14', fg='#FF00FF'))
        
        # Info text
        info_text = "NOTE: ENTER A VALID NUMBER IN THE APPROPRIATE BASE. HEXADECIMAL CAN USE A-F (CASE INSENSITIVE)."
        info_label = tk.Label(self.canvas, text=info_text, wraplength=600, justify=tk.CENTER, 
                             font=('Consolas', 9), bg='#0A0A14', fg='#8888FF')
        info_label.place(relx=0.5, rely=0.92, anchor=tk.CENTER)
        
        # Draw initial background pattern
        self.update_background_and_label()
        
        # Add some tech elements to the background
        self.draw_circuit_pattern()
        
    def draw_circuit_pattern(self):
        """Draw circuit board patterns in the background"""
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        
        if width <= 1 or height <= 1:
            self.root.after(100, self.draw_circuit_pattern)
            return
            
        self.canvas.delete("circuit")
        
        # Draw circuit board lines
        for i in range(0, width, 30):
            self.canvas.create_line(i, 0, i, height, fill='#004444', width=1, tags="circuit")
        for i in range(0, height, 30):
            self.canvas.create_line(0, i, width, i, fill='#004444', width=1, tags="circuit")
            
        # Draw some connection points
        for i in range(20):
            x = random.randint(0, width)
            y = random.randint(0, height)
            size = random.randint(2, 4)
            self.canvas.create_oval(x-size, y-size, x+size, y+size, fill='#00FFAA', outline='', tags="circuit")
        
    def update_background_and_label(self, event=None):
        """Update the background pattern and input label based on the selected conversion type"""
        conversion = self.conversion_var.get()
        
        # Update input label
        if conversion.startswith("Binary"):
            self.input_label.config(text="BINARY NUMBER:")
            pattern_type = "binary"
        elif conversion.startswith("Decimal"):
            self.input_label.config(text="DECIMAL NUMBER:")
            pattern_type = "decimal"
        elif conversion.startswith("Octal"):
            self.input_label.config(text="OCTAL NUMBER:")
            pattern_type = "octal"
        elif conversion.startswith("Hexadecimal"):
            self.input_label.config(text="HEXADECIMAL NUMBER:")
            pattern_type = "hex"
            
        # Update background pattern
        self.draw_background_pattern(pattern_type)
        
    def draw_background_pattern(self, pattern_type):
        """Draw a tech-themed background pattern based on the conversion type"""
        self.canvas.delete("pattern")
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        
        if width <= 1 or height <= 1:
            self.root.after(100, lambda: self.draw_background_pattern(pattern_type))
            return
            
        # Draw different tech patterns based on conversion type
        if pattern_type == "binary":
            # Binary pattern (0s and 1s) with neon effect
            for i in range(150):
                x = random.randint(0, width)
                y = random.randint(0, height)
                digit = random.choice(["0", "1"])
                color = random.choice(["#00FFAA", "#00FFFF", "#FF00FF"])
                self.canvas.create_text(x, y, text=digit, fill=color, 
                                       font=('Consolas', 8, 'bold'), tags="pattern")
                
        elif pattern_type == "decimal":
            # Decimal pattern (0-9 digits) with neon effect
            for i in range(120):
                x = random.randint(0, width)
                y = random.randint(0, height)
                digit = str(random.randint(0, 9))
                color = random.choice(["#00FFAA", "#00FFFF", "#FF00FF"])
                self.canvas.create_text(x, y, text=digit, fill=color, 
                                       font=('Consolas', 8, 'bold'), tags="pattern")
                
        elif pattern_type == "octal":
            # Octal pattern (0-7 digits) with neon effect
            for i in range(120):
                x = random.randint(0, width)
                y = random.randint(0, height)
                digit = str(random.randint(0, 7))
                color = random.choice(["#00FFAA", "#00FFFF", "#FF00FF"])
                self.canvas.create_text(x, y, text=digit, fill=color, 
                                       font=('Consolas', 8, 'bold'), tags="pattern")
                
        elif pattern_type == "hex":
            # Hexadecimal pattern (0-9, A-F) with neon effect
            for i in range(120):
                x = random.randint(0, width)
                y = random.randint(0, height)
                digit = random.choice(["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", 
                                      "A", "B", "C", "D", "E", "F"])
                color = random.choice(["#00FFAA", "#00FFFF", "#FF00FF"])
                self.canvas.create_text(x, y, text=digit, fill=color, 
                                       font=('Consolas', 8, 'bold'), tags="pattern")
        
    def convert(self, event=None):
        """Perform the conversion based on user selection"""
        conversion = self.conversion_var.get()
        input_val = self.input_var.get().strip()
        
        if not input_val:
            self.result_var.set("")
            return
            
        try:
            if conversion == "Binary to Decimal":
                result = self.binary_to_decimal(input_val)
            elif conversion == "Binary to Octal":
                result = self.binary_to_octal(input_val)
            elif conversion == "Binary to Hexadecimal":
                result = self.binary_to_hexadecimal(input_val)
            elif conversion == "Decimal to Binary":
                result = self.decimal_to_binary(input_val)
            elif conversion == "Decimal to Octal":
                result = self.decimal_to_octal(input_val)
            elif conversion == "Decimal to Hexadecimal":
                result = self.decimal_to_hexadecimal(input_val)
            elif conversion == "Octal to Binary":
                result = self.octal_to_binary(input_val)
            elif conversion == "Octal to Decimal":
                result = self.octal_to_decimal(input_val)
            elif conversion == "Octal to Hexadecimal":
                result = self.octal_to_hexadecimal(input_val)
            elif conversion == "Hexadecimal to Binary":
                result = self.hexadecimal_to_binary(input_val)
            elif conversion == "Hexadecimal to Decimal":
                result = self.hexadecimal_to_decimal(input_val)
            elif conversion == "Hexadecimal to Octal":
                result = self.hexadecimal_to_octal(input_val)
            else:
                result = "Invalid conversion type"
                
            self.result_var.set(str(result))
            
        except Exception as e:
            self.result_var.set("Invalid input")
        
    def clear(self):
        """Clear input and result fields"""
        self.input_var.set("")
        self.result_var.set("")
        
    # Conversion functions
    def binary_to_decimal(self, binary):
        """Convert binary number to decimal"""
        try:
            return int(binary, 2)
        except ValueError:
            return "Invalid binary number!"

    def binary_to_octal(self, binary):
        """Convert binary number to octal"""
        decimal = self.binary_to_decimal(binary)
        if isinstance(decimal, int):
            return oct(decimal)[2:]
        return decimal

    def binary_to_hexadecimal(self, binary):
        """Convert binary number to hexadecimal"""
        decimal = self.binary_to_decimal(binary)
        if isinstance(decimal, int):
            return hex(decimal)[2:].upper()
        return decimal

    def decimal_to_binary(self, decimal):
        """Convert decimal number to binary"""
        try:
            return bin(int(decimal))[2:]
        except ValueError:
            return "Invalid decimal number!"

    def decimal_to_octal(self, decimal):
        """Convert decimal number to octal"""
        try:
            return oct(int(decimal))[2:]
        except ValueError:
            return "Invalid decimal number!"

    def decimal_to_hexadecimal(self, decimal):
        """Convert decimal number to hexadecimal"""
        try:
            return hex(int(decimal))[2:].upper()
        except ValueError:
            return "Invalid decimal number!"

    def octal_to_binary(self, octal):
        """Convert octal number to binary"""
        try:
            decimal = int(octal, 8)
            return bin(decimal)[2:]
        except ValueError:
            return "Invalid octal number!"

    def octal_to_decimal(self, octal):
        """Convert octal number to decimal"""
        try:
            return int(octal, 8)
        except ValueError:
            return "Invalid octal number!"

    def octal_to_hexadecimal(self, octal):
        """Convert octal number to hexadecimal"""
        decimal = self.octal_to_decimal(octal)
        if isinstance(decimal, int):
            return hex(decimal)[2:].upper()
        return decimal

    def hexadecimal_to_binary(self, hexadecimal):
        """Convert hexadecimal number to binary"""
        try:
            decimal = int(hexadecimal, 16)
            return bin(decimal)[2:]
        except ValueError:
            return "Invalid hexadecimal number!"

    def hexadecimal_to_decimal(self, hexadecimal):
        """Convert hexadecimal number to decimal"""
        try:
            return int(hexadecimal, 16)
        except ValueError:
            return "Invalid hexadecimal number!"

    def hexadecimal_to_octal(self, hexadecimal):
        """Convert hexadecimal number to octal"""
        decimal = self.hexadecimal_to_decimal(hexadecimal)
        if isinstance(decimal, int):
            return oct(decimal)[2:]
        return decimal

if __name__ == "__main__":
    root = tk.Tk()
    app = NumberConversionApp(root)
    root.mainloop()
