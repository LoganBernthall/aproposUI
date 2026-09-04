import os
import gi
gi.require_version("Gtk", "3.0")
import subprocess
from gi.repository import Gtk

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
GLADE_FILE = os.path.join(BASE_DIR, "main.glade")
SCRIPT_PATH = os.path.abspath(os.path.join(BASE_DIR, "..", "Scripts", "Searcher.sh"))

class Handler:
    def __init__(self, builder):
        self.search_entry = builder.get_object("search_entry")
        self.output_view = builder.get_object("output_view")
        print("output_view:", self.output_view)

    def on_window_destroy(self, *args):
        Gtk.main_quit()

    def on_search_entry_activate(self, entry):
        pass

    def on_search_button_clicked(self, button):
        self.run_search()
    
    def run_search(self):
        query = self.search_entry.get_text().strip()
        if not query:
            return

        try:
            result = subprocess.run(
                [SCRIPT_PATH, query],
                capture_output=True,
                text=True
            )
            print("return code:", result.returncode)
            print("stdout:", repr(result.stdout))
            print("stderr:", repr(result.stderr))
            output_text = result.stdout if result.returncode == 0 else result.stderr
        except (FileNotFoundError, PermissionError) as e:
            output_text = f"Couldn't run script: {e}"
            print("exception:", e)

        print("output_text:", repr(output_text))

        buffer = self.output_view.get_buffer()
        buffer.set_text(output_text)

        self.search_entry.set_text("")
    


builder = Gtk.Builder()
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
GLADE_FILE = os.path.join(BASE_DIR, "main.glade")
SCRIPT_PATH = os.path.abspath(os.path.join(BASE_DIR, "..", "Scripts", "Searcher.sh"))
builder.add_from_file(GLADE_FILE)
builder.connect_signals(Handler(builder))

window = builder.get_object("window")
window.show_all()

Gtk.main()