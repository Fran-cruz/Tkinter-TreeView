import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Demostración de Treeview")
root.geometry("1200x750")

tk.Label(
    root,
    text="Demostración interactiva de ttk.Treeview",
    font=("Helvetica", 14, "bold"),
    bg="#f0f0f0",
    pady=8
).pack(fill="x")

# Contenedor principal del Treeview
frame_tree = ttk.Frame(root)
frame_tree.pack(fill="both", expand=True, padx=10, pady=5)

# Barras de desplazamiento
scroll_y = ttk.Scrollbar(frame_tree, orient="vertical")
scroll_y.pack(side="right", fill="y")

scroll_x = ttk.Scrollbar(frame_tree, orient="horizontal")
scroll_x.pack(side="bottom", fill="x")

# Creación del Treeview
tree = ttk.Treeview(
    frame_tree,
    columns=("tamaño", "modificado", "tipo"),
    displaycolumns="#all",
    height=22,
    selectmode="extended",
    show="tree headings"
)
tree.pack(fill="both", expand=True, side="left")

tree.configure(yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set)
scroll_y.configure(command=tree.yview)
scroll_x.configure(command=tree.xview)

# ───────────────────────────────────────────────
# Población inicial de datos
# ───────────────────────────────────────────────
padre1 = tree.insert("", "end", iid="docs", text="Documentos",
                     values=("1.2 MB", "2026-01-15", "Carpeta"),
                     open=True, tags="carpeta")
tree.insert(padre1, "end", text="informe.pdf",
            values=("245 KB", "2026-01-10", "PDF"), tags=("archivo", "importante"))
tree.insert(padre1, "end", text="presupuesto.xlsx",
            values=("89 KB", "2026-01-12", "Hoja"), tags="archivo")

padre2 = tree.insert("", "end", iid="img", text="Imágenes",
                     values=("456 MB", "2026-02-01", "Carpeta"),
                     open=False, tags="carpeta")
tree.insert(padre2, "end", text="vacaciones.jpg",
            values=("3.2 MB", "2026-01-20", "Imagen"), tags="archivo")
            
padre3 = tree.insert("", "end", iid="notas", text="Notas alumnos Progra Multi",
		     values=("999 TB", "2026-02-01", "Carpeta"),
                     open=True, tags="carpeta")
tree.insert(padre3, "end", text="Notitas.excel",
            values=("999 TB", "2026-01-20", "Documento de Excel"), tags="archivo")
            
# ───────────────────────────────────────────────
# Configuración de columnas y encabezados
# ───────────────────────────────────────────────
tree.column("#0", width=300, minwidth=180, stretch=False, anchor="w")
tree.column("tamaño", width=110, anchor="e")
tree.column("modificado", width=140, anchor="center")
tree.column("tipo", width=110, anchor="w")

tree.heading("#0", text="Nombre", anchor="w")
tree.heading("tamaño", text="Tamaño", anchor="e")
tree.heading("modificado", text="Modificado", anchor="center")
tree.heading("tipo", text="Tipo")

# ───────────────────────────────────────────────
# Estilos con tags
# ───────────────────────────────────────────────
tree.tag_configure("carpeta", background="#e6f3ff", foreground="#1e40af")
tree.tag_configure("archivo", foreground="#166534")
tree.tag_configure("importante", background="#fef3f2")

# ───────────────────────────────────────────────
# Panel de controles
# ───────────────────────────────────────────────
frame_controles = ttk.LabelFrame(root, text="Acciones")
frame_controles.pack(fill="x", padx=10, pady=(0,10))

btn_frame = ttk.Frame(frame_controles)
btn_frame.pack(fill="x", padx=10, pady=10)

def seleccionado():
    sel = tree.selection()
    return sel[0] if sel else None

ttk.Button(btn_frame, text="Añadir hijo al seleccionado",
           command=lambda: tree.insert(seleccionado() or "", "end",
                                       text="Nuevo elemento",
                                       values=("0 KB", "Ahora", "Archivo"),
                                       tags="archivo")
           ).grid(row=0, column=0, padx=8, pady=6, sticky="ew")

ttk.Button(btn_frame, text="Eliminar seleccionado",
           command=lambda: tree.delete(*tree.selection()) if tree.selection() else None
           ).grid(row=0, column=1, padx=8, pady=6, sticky="ew")

ttk.Button(btn_frame, text="Mover seleccionado a raíz",
           command=lambda: (s := seleccionado()) and tree.move(s, "", "end")
           ).grid(row=0, column=2, padx=8, pady=6, sticky="ew")

ttk.Button(btn_frame, text="Cambiar tamaño a 999 TB",
           command=lambda: (s := seleccionado()) and tree.set(s, "tamaño", "999 TB")
           ).grid(row=0, column=3, padx=8, pady=6, sticky="ew")

# Ajuste de layout
root.columnconfigure(0, weight=1)
root.rowconfigure(1, weight=1)

root.mainloop()
