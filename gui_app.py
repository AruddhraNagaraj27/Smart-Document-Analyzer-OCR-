"""
Smart Document Analyzer - Desktop GUI Application
Modern desktop interface using tkinter
"""

import tkinter as tk
from tkinter import filedialog, messagebox, ttk, scrolledtext
import os
import threading
from pathlib import Path
from PIL import Image, ImageTk
import json
from main import SmartDocumentAnalyzer
from enhanced_report import EnhancedReportGenerator


class SmartDocumentAnalyzerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart Document Analyzer - Desktop Edition")
        self.root.geometry("1400x900")
        self.root.configure(bg="#f8f9fa")
        
        # Set icon and style
        self.setup_styles()
        
        # Initialize analyzer
        self.analyzer = None
        self.analysis_result = None
        self.structured_data = None
        self.current_file = None
        
        # Create UI
        self.create_ui()
        
    def setup_styles(self):
        """Setup custom styles"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Define colors
        self.primary_color = "#667eea"
        self.secondary_color = "#764ba2"
        self.success_color = "#27ae60"
        self.danger_color = "#e74c3c"
        self.light_color = "#f8f9fa"
        self.dark_color = "#2c3e50"
        
        # Configure styles
        style.configure('Title.TLabel', font=('Segoe UI', 14, 'bold'), background='#f8f9fa')
        style.configure('Header.TLabel', font=('Segoe UI', 12, 'bold'), background='#f8f9fa')
        style.configure('Normal.TLabel', font=('Segoe UI', 10), background='#f8f9fa')
        
    def create_ui(self):
        """Create main UI"""
        # Main container
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Header
        header_frame = ttk.Frame(main_frame)
        header_frame.pack(fill='x', pady=(0, 20))
        
        title = ttk.Label(
            header_frame,
            text="📄 Smart Document Analyzer",
            style='Title.TLabel'
        )
        title.pack(side='left')
        
        subtitle = ttk.Label(
            header_frame,
            text="Professional OCR & NLP Document Processing",
            font=('Segoe UI', 10),
            background='#f8f9fa',
            foreground='#666'
        )
        subtitle.pack(side='left', padx=(15, 0))
        
        # Main content grid
        content_frame = ttk.Frame(main_frame)
        content_frame.pack(fill='both', expand=True)
        
        # Left panel - Upload & Settings
        left_panel = self.create_left_panel(content_frame)
        left_panel.pack(side='left', fill='both', padx=(0, 10), expand=False)
        
        # Right panel - Results
        right_panel = self.create_right_panel(content_frame)
        right_panel.pack(side='left', fill='both', expand=True)
        
    def create_left_panel(self, parent):
        """Create left panel with upload and settings"""
        panel = ttk.LabelFrame(parent, text="📤 Document Upload & Settings", padding=15)
        
        # File selection
        file_frame = ttk.Frame(panel)
        file_frame.pack(fill='x', pady=(0, 20))
        
        ttk.Label(file_frame, text="Selected File:", style='Header.TLabel').pack()
        
        self.file_label = ttk.Label(
            file_frame,
            text="No file selected",
            foreground='#999',
            font=('Segoe UI', 9)
        )
        self.file_label.pack(fill='x', pady=(5, 0))
        
        self.browse_btn = ttk.Button(
            file_frame,
            text="📁 Browse File",
            command=self.browse_file
        )
        self.browse_btn.pack(fill='x', pady=(10, 0))
        
        # Separator
        ttk.Separator(panel, orient='horizontal').pack(fill='x', pady=15)
        
        # Settings
        settings_frame = ttk.Frame(panel)
        settings_frame.pack(fill='x', pady=(0, 20))
        
        ttk.Label(settings_frame, text="⚙️ Settings", style='Header.TLabel').pack(anchor='w')
        
        # Language selection
        ttk.Label(settings_frame, text="Language:", style='Normal.TLabel').pack(anchor='w', pady=(10, 5))
        self.language_var = tk.StringVar(value='eng')
        language_combo = ttk.Combobox(
            settings_frame,
            textvariable=self.language_var,
            values=['eng', 'hin', 'spa', 'fra', 'deu', 'por', 'ita', 'rus'],
            state='readonly',
            width=30
        )
        language_combo.pack(fill='x')
        
        # Output format
        ttk.Label(settings_frame, text="Output Format:", style='Normal.TLabel').pack(anchor='w', pady=(10, 5))
        self.format_var = tk.StringVar(value='all')
        format_combo = ttk.Combobox(
            settings_frame,
            textvariable=self.format_var,
            values=['json', 'html', 'txt', 'all'],
            state='readonly',
            width=30
        )
        format_combo.pack(fill='x')
        
        # Checkboxes
        ttk.Separator(panel, orient='horizontal').pack(fill='x', pady=15)
        
        self.preprocess_var = tk.BooleanVar(value=True)
        preprocess_check = ttk.Checkbutton(
            panel,
            text="✓ Enable Image Preprocessing",
            variable=self.preprocess_var
        )
        preprocess_check.pack(anchor='w', pady=5)
        
        self.confidence_var = tk.BooleanVar(value=False)
        confidence_check = ttk.Checkbutton(
            panel,
            text="✓ Extract Confidence Scores",
            variable=self.confidence_var
        )
        confidence_check.pack(anchor='w', pady=5)
        
        # Separator
        ttk.Separator(panel, orient='horizontal').pack(fill='x', pady=15)
        
        # Action buttons
        button_frame = ttk.Frame(panel)
        button_frame.pack(fill='x', pady=(0, 10))
        
        self.analyze_btn = ttk.Button(
            button_frame,
            text="🔍 Analyze Document",
            command=self.analyze_document
        )
        self.analyze_btn.pack(fill='x', pady=(0, 5))
        
        self.export_btn = ttk.Button(
            button_frame,
            text="💾 Export Results",
            command=self.export_results,
            state='disabled'
        )
        self.export_btn.pack(fill='x')
        
        # Status
        ttk.Separator(panel, orient='horizontal').pack(fill='x', pady=15)
        
        ttk.Label(panel, text="Status:", style='Header.TLabel').pack(anchor='w')
        
        self.status_label = ttk.Label(
            panel,
            text="Ready",
            foreground='#27ae60',
            font=('Segoe UI', 9)
        )
        self.status_label.pack(anchor='w', pady=(5, 0))
        
        # Progress bar
        self.progress = ttk.Progressbar(
            panel,
            mode='indeterminate'
        )
        self.progress.pack(fill='x', pady=(10, 0))
        
        return panel
        
    def create_right_panel(self, parent):
        """Create right panel with results"""
        panel = ttk.LabelFrame(parent, text="📊 Analysis Results", padding=15)
        
        # Tabs for different views
        notebook = ttk.Notebook(panel)
        notebook.pack(fill='both', expand=True)
        
        # Statistics tab
        stats_frame = ttk.Frame(notebook)
        notebook.add(stats_frame, text="📈 Statistics")
        self.create_stats_tab(stats_frame)
        
        # Text tab
        text_frame = ttk.Frame(notebook)
        notebook.add(text_frame, text="📖 Extracted Text")
        self.create_text_tab(text_frame)
        
        # Entities tab
        entities_frame = ttk.Frame(notebook)
        notebook.add(entities_frame, text="🏷️ Entities")
        self.create_entities_tab(entities_frame)
        
        # Patterns tab
        patterns_frame = ttk.Frame(notebook)
        notebook.add(patterns_frame, text="🔎 Patterns")
        self.create_patterns_tab(patterns_frame)
        
        return panel
        
    def create_stats_tab(self, parent):
        """Create statistics display tab"""
        stats_frame = ttk.Frame(parent, padding=15)
        stats_frame.pack(fill='both', expand=True)
        
        # Stats grid
        grid_frame = ttk.Frame(stats_frame)
        grid_frame.pack(fill='x', pady=(0, 20))
        
        # Create stat boxes
        for i, (label, var_name) in enumerate([
            ('Lines', 'lines'),
            ('Words', 'words'),
            ('Characters', 'chars'),
            ('Entities', 'entities'),
        ]):
            box = ttk.Frame(grid_frame, relief='solid', borderwidth=1)
            box.grid(row=0, column=i, padx=5, pady=5, sticky='ew', ipadx=10, ipady=15)
            grid_frame.columnconfigure(i, weight=1)
            
            value_label = ttk.Label(box, text="0", font=('Segoe UI', 20, 'bold'), foreground=self.primary_color)
            value_label.pack()
            
            label_widget = ttk.Label(box, text=label, font=('Segoe UI', 9), foreground='#666')
            label_widget.pack()
            
            setattr(self, f'{var_name}_label', value_label)
        
        # Details
        details_frame = ttk.LabelFrame(stats_frame, text="📋 Details", padding=10)
        details_frame.pack(fill='both', expand=True)
        
        self.details_text = scrolledtext.ScrolledText(
            details_frame,
            height=15,
            width=60,
            font=('Courier New', 9),
            state='disabled'
        )
        self.details_text.pack(fill='both', expand=True)
        
    def create_text_tab(self, parent):
        """Create extracted text display tab"""
        text_frame = ttk.Frame(parent, padding=10)
        text_frame.pack(fill='both', expand=True)
        
        self.extracted_text = scrolledtext.ScrolledText(
            text_frame,
            height=20,
            width=80,
            font=('Courier New', 10),
            wrap='word',
            state='disabled'
        )
        self.extracted_text.pack(fill='both', expand=True)
        
    def create_entities_tab(self, parent):
        """Create entities display tab"""
        entities_frame = ttk.Frame(parent, padding=10)
        entities_frame.pack(fill='both', expand=True)
        
        # Treeview for entities
        columns = ('Type', 'Value')
        self.entities_tree = ttk.Treeview(
            entities_frame,
            columns=columns,
            height=20,
            show='tree headings'
        )
        self.entities_tree.column('#0', width=0, stretch=False)
        self.entities_tree.column('Type', anchor='w', width=150)
        self.entities_tree.column('Value', anchor='w', width=300)
        
        self.entities_tree.heading('Type', text='Entity Type')
        self.entities_tree.heading('Value', text='Value')
        
        scrollbar = ttk.Scrollbar(entities_frame, orient='vertical', command=self.entities_tree.yview)
        self.entities_tree.configure(yscroll=scrollbar.set)
        
        self.entities_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
    def create_patterns_tab(self, parent):
        """Create patterns display tab"""
        patterns_frame = ttk.Frame(parent, padding=10)
        patterns_frame.pack(fill='both', expand=True)
        
        # Treeview for patterns
        columns = ('Type', 'Count', 'Sample')
        self.patterns_tree = ttk.Treeview(
            patterns_frame,
            columns=columns,
            height=20,
            show='tree headings'
        )
        self.patterns_tree.column('#0', width=0, stretch=False)
        self.patterns_tree.column('Type', anchor='w', width=150)
        self.patterns_tree.column('Count', anchor='center', width=100)
        self.patterns_tree.column('Sample', anchor='w', width=250)
        
        self.patterns_tree.heading('Type', text='Pattern Type')
        self.patterns_tree.heading('Count', text='Count')
        self.patterns_tree.heading('Sample', text='Sample Match')
        
        scrollbar = ttk.Scrollbar(patterns_frame, orient='vertical', command=self.patterns_tree.yview)
        self.patterns_tree.configure(yscroll=scrollbar.set)
        
        self.patterns_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
    def browse_file(self):
        """Browse and select a file"""
        file_path = filedialog.askopenfilename(
            title="Select a document image",
            filetypes=[
                ("Image files", "*.png *.jpg *.jpeg *.bmp *.tiff *.gif"),
                ("PNG files", "*.png"),
                ("JPEG files", "*.jpg *.jpeg"),
                ("All files", "*.*")
            ]
        )
        
        if file_path:
            self.current_file = file_path
            filename = Path(file_path).name
            self.file_label.config(text=f"✓ {filename}", foreground='#27ae60')
            
    def analyze_document(self):
        """Analyze the selected document"""
        if not self.current_file:
            messagebox.showwarning("Warning", "Please select a document first")
            return
        
        # Run analysis in separate thread
        thread = threading.Thread(target=self._analyze_thread)
        thread.start()
        
    def _analyze_thread(self):
        """Run analysis in background thread"""
        try:
            self.progress.start()
            self.status_label.config(text="Analyzing...", foreground='#f39c12')
            self.analyze_btn.config(state='disabled')
            
            # Initialize analyzer
            lang = self.language_var.get()
            preprocess = self.preprocess_var.get()
            extract_conf = self.confidence_var.get()
            
            self.analyzer = SmartDocumentAnalyzer(lang=lang, preprocess=preprocess)
            
            # Analyze
            self.analysis_result, self.structured_data = self.analyzer.analyze_document(
                self.current_file,
                extract_confidence=extract_conf
            )
            
            # Update UI
            self.root.after(0, self.display_results)
            
            self.status_label.config(text="✓ Analysis completed", foreground='#27ae60')
            self.export_btn.config(state='normal')
            
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("Error", str(e)))
            self.status_label.config(text="✗ Analysis failed", foreground='#e74c3c')
        
        finally:
            self.progress.stop()
            self.analyze_btn.config(state='normal')
            
    def display_results(self):
        """Display analysis results"""
        if not self.analysis_result:
            return
        
        # Update stats
        self.lines_label.config(text=str(len(self.analysis_result.get('lines', []))))
        self.words_label.config(text=str(len(self.analysis_result.get('words', []))))
        self.chars_label.config(text=str(self.analysis_result.get('character_count', 0)))
        
        total_entities = sum(
            len(v) for v in self.structured_data.get('entities', {}).values()
        )
        self.entities_label.config(text=str(total_entities))
        
        # Update text
        self.extracted_text.config(state='normal')
        self.extracted_text.delete('1.0', 'end')
        self.extracted_text.insert('1.0', self.analysis_result.get('raw_text', ''))
        self.extracted_text.config(state='disabled')
        
        # Update details
        details = f"""
Language: {self.language_var.get()}
Total Lines: {len(self.analysis_result.get('lines', []))}
Total Words: {len(self.analysis_result.get('words', []))}
Total Characters: {self.analysis_result.get('character_count', 0)}
Total Unique Lines: {self.analysis_result.get('line_count', 0)}

Text Statistics:
- Average words per line: {self.structured_data.get('text_statistics', {}).get('avg_words_per_line', 0):.2f}
- Average characters per word: {self.structured_data.get('text_statistics', {}).get('avg_chars_per_word', 0):.2f}
- Total sentences: {self.structured_data.get('text_statistics', {}).get('total_sentences', 0)}

Content Detection:
- Contact info found: {self.structured_data.get('key_information', {}).get('has_contact_info', False)}
- URLs found: {self.structured_data.get('key_information', {}).get('has_urls', False)}
- Numbers found: {self.structured_data.get('key_information', {}).get('has_numbers', False)}
- Currency found: {self.structured_data.get('key_information', {}).get('has_currency', False)}
        """
        self.details_text.config(state='normal')
        self.details_text.delete('1.0', 'end')
        self.details_text.insert('1.0', details)
        self.details_text.config(state='disabled')
        
        # Update entities tree
        self.entities_tree.delete(*self.entities_tree.get_children())
        for entity_type, entities in self.structured_data.get('entities', {}).items():
            if entities:
                parent = self.entities_tree.insert('', 'end', text=entity_type, open=True)
                for entity in entities[:10]:  # Show first 10
                    self.entities_tree.insert(parent, 'end', values=(entity_type, entity))
        
        # Update patterns tree
        self.patterns_tree.delete(*self.patterns_tree.get_children())
        for pattern_type, matches in self.structured_data.get('patterns', {}).items():
            if matches:
                sample = matches[0][:50] if matches[0] else ""
                self.patterns_tree.insert(
                    '',
                    'end',
                    values=(pattern_type.replace('_', ' ').title(), len(matches), sample)
                )
        
    def export_results(self):
        """Export results to file"""
        if not self.analysis_result:
            messagebox.showwarning("Warning", "No analysis results to export")
            return
        
        folder = filedialog.askdirectory(title="Select export folder")
        if not folder:
            return
        
        try:
            self.analyzer.save_results(
                self.analysis_result,
                self.structured_data,
                folder,
                format=self.format_var.get()
            )
            messagebox.showinfo("Success", f"Results exported to:\n{folder}")
        except Exception as e:
            messagebox.showerror("Error", f"Export failed:\n{str(e)}")


def main():
    root = tk.Tk()
    app = SmartDocumentAnalyzerGUI(root)
    root.mainloop()


if __name__ == '__main__':
    main()
