import tkinter as tk
from tkinter import messagebox
window=tk.Tk()
def calculate():
    amount=int(t1.get())
    if amount<0:
        messagebox.showerror("Error","Invalid Amount")
    denominations=[100,20,10,5,1]
    t2.delete("1.0",tk.END)
    for note in denominations:
        count=amount//note
        if count>0:
            t2.insert(tk.END,f"{note}x{count}\n")
        amount=amount%note
        
window.title("Denomination Calculator")
window.geometry(("300x300"))

l=tk.Label(window,text="Enter the amount:")
l.pack(pady=10)

t1=tk.Entry(window)
t1.pack(pady=10)

btn=tk.Button(window,text="Calculate", command=calculate)
btn.pack(pady=10)

t2=tk.Text(window, height=15, width=20)
t2.pack()
window.mainloop()