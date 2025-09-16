import tkinter as tk
from tkinter import ttk
from audio_player import AudioPlayer
from autocomplete import get_suggestions, get_exact_match
from words import ALL_WORDS

class VoxTTS:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("vox tts")
        self.root.geometry("400x300")
        
        self.audio_player = AudioPlayer()
        self.setup_ui()
    
    def setup_ui(self):
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        ttk.Label(main_frame, text="type words:").grid(row=0, column=0, sticky=tk.W, pady=(0, 5))
        
        self.text_var = tk.StringVar()
        self.text_var.trace('w', self.on_text_change)
        self.entry = ttk.Entry(main_frame, textvariable=self.text_var, width=40)
        self.entry.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        self.entry.bind('<Return>', self.play_text)
        
        self.suggestions_label = ttk.Label(main_frame, text="suggestions:")
        self.suggestions_label.grid(row=2, column=0, sticky=tk.W, pady=(0, 5))
        
        self.suggestions_frame = ttk.Frame(main_frame)
        self.suggestions_frame.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        
        controls_frame = ttk.Frame(main_frame)
        controls_frame.grid(row=4, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(10, 0))
        
        ttk.Button(controls_frame, text="play", command=self.play_text).grid(row=0, column=0, padx=(0, 5))
        ttk.Button(controls_frame, text="stop", command=self.stop_audio).grid(row=0, column=1, padx=5)
        ttk.Button(controls_frame, text="clear", command=self.clear_text).grid(row=0, column=2, padx=5)
        ttk.Button(controls_frame, text="word list", command=self.open_word_browser).grid(row=0, column=3, padx=(5, 0))
        
        settings_frame = ttk.LabelFrame(main_frame, text="audio settings", padding="5")
        settings_frame.grid(row=5, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(10, 0))
        
        ttk.Label(settings_frame, text="volume:").grid(row=0, column=0, sticky=tk.W)
        self.volume_var = tk.DoubleVar(value=0.7)
        volume_scale = ttk.Scale(settings_frame, from_=0.0, to=1.0, variable=self.volume_var, 
                                orient=tk.HORIZONTAL, length=100, command=self.on_volume_change)
        volume_scale.grid(row=0, column=1, padx=(5, 5), sticky=(tk.W, tk.E))
        self.volume_label = ttk.Label(settings_frame, text="70%")
        self.volume_label.grid(row=0, column=2, sticky=tk.W)
        
        ttk.Label(settings_frame, text="word spacing:").grid(row=0, column=3, sticky=tk.W, padx=(10, 0))
        self.spacing_var = tk.IntVar(value=100)
        spacing_scale = ttk.Scale(settings_frame, from_=0, to=500, variable=self.spacing_var,
                                 orient=tk.HORIZONTAL, length=100, command=self.on_spacing_change)
        spacing_scale.grid(row=0, column=4, padx=(5, 5), sticky=(tk.W, tk.E))
        self.spacing_label = ttk.Label(settings_frame, text="100ms")
        self.spacing_label.grid(row=0, column=5, sticky=tk.W)
        
        settings_frame.columnconfigure(1, weight=1)
        settings_frame.columnconfigure(4, weight=1)
        
        self.root.columnconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        
        self.entry.focus()
    
    def on_text_change(self, *args):
        text = self.text_var.get()
        current_word = text.split()[-1] if text else ""
        
        for widget in self.suggestions_frame.winfo_children():
            widget.destroy()
        
        if current_word:
            suggestions = get_suggestions(current_word)
            for i, suggestion in enumerate(suggestions):
                btn = ttk.Button(
                    self.suggestions_frame, 
                    text=suggestion,
                    command=lambda s=suggestion: self.select_suggestion(s)
                )
                btn.grid(row=i//3, column=i%3, padx=2, pady=2, sticky=tk.W)
    
    def select_suggestion(self, suggestion):
        words = self.text_var.get().split()
        if words:
            words[-1] = suggestion
        else:
            words = [suggestion]
        self.text_var.set(" ".join(words) + " ")
        self.entry.icursor(tk.END)
    
    def play_text(self, event=None):
        text = self.text_var.get().strip()
        if text:
            import threading
            threading.Thread(target=self.audio_player.play_text, args=(text,), daemon=True).start()
    
    def stop_audio(self):
        self.audio_player.stop()
    
    def on_volume_change(self, value):
        volume = float(value)
        self.audio_player.set_volume(volume)
        self.volume_label.config(text=f"{int(volume * 100)}%")
    
    def on_spacing_change(self, value):
        spacing = int(float(value))
        self.audio_player.set_word_spacing(spacing)
        self.spacing_label.config(text=f"{spacing}ms")
    
    def open_word_browser(self):
        WordBrowser(self.root, self.select_words_from_browser)
    
    def select_words_from_browser(self, selected_words):
        current_text = self.text_var.get().strip()
        if current_text:
            new_text = current_text + " " + " ".join(selected_words)
        else:
            new_text = " ".join(selected_words)
        self.text_var.set(new_text + " ")
        self.entry.icursor(tk.END)
    
    def clear_text(self):
        self.text_var.set("")
        self.entry.focus()
    
    def run(self):
        self.root.mainloop()

class WordBrowser:
    def __init__(self, parent, callback):
        self.callback = callback
        self.selected_words = []
        
        self.window = tk.Toplevel(parent)
        self.window.title("word browser")
        self.window.geometry("400x500")
        self.window.grab_set()
        
        self.setup_ui()
        self.populate_list()
    
    def setup_ui(self):
        main_frame = ttk.Frame(self.window, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(main_frame, text="search:").pack(anchor=tk.W)
        
        self.search_var = tk.StringVar()
        self.search_var.trace('w', self.on_search_change)
        search_entry = ttk.Entry(main_frame, textvariable=self.search_var, width=50)
        search_entry.pack(fill=tk.X, pady=(0, 10))
        search_entry.focus()
        
        list_frame = ttk.Frame(main_frame)
        list_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        scrollbar = ttk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.listbox = tk.Listbox(list_frame, yscrollcommand=scrollbar.set, selectmode=tk.EXTENDED)
        self.listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.listbox.yview)
        
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X)
        
        ttk.Button(button_frame, text="add selected", command=self.add_selected).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(button_frame, text="clear selection", command=self.clear_selection).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="close", command=self.window.destroy).pack(side=tk.RIGHT)
    
    def populate_list(self, filter_text=""):
        self.listbox.delete(0, tk.END)
        filtered_words = [word for word in ALL_WORDS if filter_text.lower() in word.lower()]
        for word in filtered_words:
            self.listbox.insert(tk.END, word)
    
    def on_search_change(self, *args):
        search_text = self.search_var.get()
        self.populate_list(search_text)
    
    def add_selected(self):
        selected_indices = self.listbox.curselection()
        selected_words = [self.listbox.get(i) for i in selected_indices]
        if selected_words:
            self.callback(selected_words)
            self.window.destroy()
    
    def clear_selection(self):
        self.listbox.selection_clear(0, tk.END)

if __name__ == "__main__":
    app = VoxTTS()
    app.run()