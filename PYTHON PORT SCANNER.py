import socket
import tkinter as tk
from tkinter import ttk, scrolledtext, filedialog
import concurrent.futures
import threading

# ----------------------------
# GLOBAL VARIABLES
# ----------------------------
scanning = False

# ----------------------------
# SERVICE DETECTION
# ----------------------------
def detect_service(port, sock):
    try:
        if port == 80 or port == 8080:
            sock.send(b"GET / HTTP/1.1\r\nHost: test\r\n\r\n")
            data = sock.recv(1024).decode(errors="ignore")
            if "HTTP" in data:
                return "HTTP Server"

        elif port == 22:
            return sock.recv(1024).decode(errors="ignore").strip()

        elif port == 21:
            return sock.recv(1024).decode(errors="ignore").strip()

    except:
        pass

    return "Unknown"

# ----------------------------
# SCAN FUNCTION
# ----------------------------
def start_scan():
    global scanning
    scanning = True

    target = target_entry.get()
    start_port = int(start_entry.get())
    end_port = int(end_entry.get())

    output_box.delete(1.0, tk.END)
    output_box.insert(tk.END, f"Scanning {target}...\n\n")

    try:
        target_ip = socket.gethostbyname(target)
    except:
        output_box.insert(tk.END, "Invalid target\n")
        return

    total_ports = end_port - start_port + 1
    progress_bar["maximum"] = total_ports
    progress_bar["value"] = 0

    def scan(port):
        if not scanning:
            return

        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(0.5)

            if sock.connect_ex((target_ip, port)) == 0:
                service = detect_service(port, sock)
                result = f"[OPEN] Port {port} | {service}\n"
                output_box.insert(tk.END, result)

            sock.close()
        except:
            pass

        progress_bar["value"] += 1

    def run():
        with concurrent.futures.ThreadPoolExecutor(max_workers=100) as executor:
            executor.map(scan, range(start_port, end_port + 1))

        output_box.insert(tk.END, "\nScan Completed\n")

    threading.Thread(target=run).start()

# ----------------------------
# STOP SCAN
# ----------------------------
def stop_scan():
    global scanning
    scanning = False
    output_box.insert(tk.END, "\nScan Stopped\n")

# ----------------------------
# SAVE RESULTS
# ----------------------------
def save_results():
    file = filedialog.asksaveasfilename(defaultextension=".txt")
    if file:
        with open(file, "w") as f:
            f.write(output_box.get(1.0, tk.END))

# ----------------------------
# GUI SETUP
# ----------------------------
window = tk.Tk()
window.title("🔥 Advanced Port Scanner GUI")
window.geometry("650x600")
window.configure(bg="#1e1e1e")

style = ttk.Style()
style.theme_use("default")

# ----------------------------
# INPUT FRAME
# ----------------------------
frame = tk.Frame(window, bg="#1e1e1e")
frame.pack(pady=10)

tk.Label(frame, text="Target:", fg="white", bg="#1e1e1e").grid(row=0, column=0)
target_entry = tk.Entry(frame, width=30)
target_entry.grid(row=0, column=1)
target_entry.insert(0, "localhost")

tk.Label(frame, text="Start Port:", fg="white", bg="#1e1e1e").grid(row=1, column=0)
start_entry = tk.Entry(frame, width=10)
start_entry.grid(row=1, column=1)
start_entry.insert(0, "1")

tk.Label(frame, text="End Port:", fg="white", bg="#1e1e1e").grid(row=2, column=0)
end_entry = tk.Entry(frame, width=10)
end_entry.grid(row=2, column=1)
end_entry.insert(0, "1024")

# ----------------------------
# BUTTONS
# ----------------------------
btn_frame = tk.Frame(window, bg="#1e1e1e")
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Start Scan 🚀", command=start_scan, bg="green").grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="Stop ❌", command=stop_scan, bg="red").grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="Save 💾", command=save_results, bg="blue").grid(row=0, column=2, padx=5)

# ----------------------------
# PROGRESS BAR
# ----------------------------
progress_bar = ttk.Progressbar(window, length=500)
progress_bar.pack(pady=10)

# ----------------------------
# OUTPUT BOX
# ----------------------------
output_box = scrolledtext.ScrolledText(window, width=75, height=25, bg="black", fg="lime")
output_box.pack()

# ----------------------------
# RUN
# ----------------------------
window.mainloop()