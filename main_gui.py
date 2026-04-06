import tkinter as tk
from tkinter import filedialog, messagebox
from tkinter import ttk
import threading

from implementations import StubPreprocessor, StubNTM, StubDatabase
from analyzer import MusicSystem

class MusicAppGUI:
    def __init__(self, root, system: MusicSystem):
        self.root = root
        self.system = system
        self.root.title("NTM Music Classifier")
        self.root.geometry("500x600")
        self.root.configure(padx=20, pady=20)

        tk.Label(root, text="NTM классификатор жанров", font=("Arial", 16, "bold")).pack(pady=10)

        self.btn_load = tk.Button(root, text="Загрузить аудиофайл", command=self.load_file, font=("Arial", 12), bg="#4CAF50", fg="white")
        self.btn_load.pack(pady=10)

        self.lbl_status = tk.Label(root, text="Ожидание файла...", font=("Arial", 10, "italic"))
        self.lbl_status.pack()

        
        self.prob_frame = tk.LabelFrame(root, text="Результаты классификации", font=("Arial", 12))
        self.prob_frame.pack(fill="both", expand=True, pady=10)
        
        self.prob_labels = [] 

        
        self.rec_frame = tk.LabelFrame(root, text="Рекомендации из БД", font=("Arial", 12))
        self.rec_frame.pack(fill="both", expand=True, pady=10)
        
        self.rec_listbox = tk.Listbox(self.rec_frame, font=("Arial", 11), height=5)
        self.rec_listbox.pack(fill="both", padx=10, pady=10)

    def load_file(self):
        file_path = filedialog.askopenfilename(filetypes=[("Audio Files", "*.mp3 *.wav *.flac")])
        if file_path:
            self.lbl_status.config(text=f"Обработка: {file_path.split('/')[-1]}...")
            self.btn_load.config(state="disabled")
            
            threading.Thread(target=self.run_analysis, args=(file_path,), daemon=True).start()

    def run_analysis(self, file_path):
        try:
            
            result = self.system.analyze(file_path)
            
            
            self.root.after(0, self.update_ui, result)
        except Exception as e:
            self.root.after(0, messagebox.showerror, "Ошибка", str(e))
            self.root.after(0, self.lbl_status.config, {"text": "Ошибка обработки"})
        finally:
            self.root.after(0, self.btn_load.config, {"state": "normal"})

    def update_ui(self, result):
        self.lbl_status.config(text="Анализ завершен успешно!")
        
        
        for widget in self.prob_frame.winfo_children():
            widget.destroy()
            
        
        for genre, prob in result["probabilities"].items():
            frame = tk.Frame(self.prob_frame)
            frame.pack(fill="x", padx=10, pady=2)
            
            tk.Label(frame, text=f"{genre}: {prob}%", width=15, anchor="w").pack(side="left")
            pb = ttk.Progressbar(frame, length=200, mode='determinate')
            pb['value'] = prob
            pb.pack(side="left", padx=5)

        self.rec_listbox.delete(0, tk.END)
        for track in result["recommendations"]:
            self.rec_listbox.insert(tk.END, f"🎵 {track}")


if __name__ == "__main__":
    
    preprocessor = StubPreprocessor()
    ntm = StubNTM()
    db = StubDatabase()
    
    system = MusicSystem(preprocessor, ntm, db)

    
    root = tk.Tk()
    app = MusicAppGUI(root, system)
    root.mainloop()