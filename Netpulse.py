import tkinter as tk
from tkinter import ttk
import speedtest
import threading
import subprocess

class NetPulse:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("NetPulse")
        self.root.geometry("400x300")
        self.root.configure(bg='#1e3a8a')
        self.show_logo()
    
    def show_logo(self):
        self.logo_frame = tk.Frame(self.root, bg='#1e3a8a')
        self.logo_frame.pack(expand=True, fill='both')
        logo_label = tk.Label(self.logo_frame, text="NetPulse", font=('Arial', 32, 'bold'), fg='white', bg='#1e3a8a')
        logo_label.pack(expand=True)
        subtitle_label = tk.Label(self.logo_frame, text="Network Speed Tester", font=('Arial', 14), fg='white', bg='#1e3a8a')
        subtitle_label.pack(pady=10)
        self.root.after(3000, self.show_speed_test)
    
    def show_speed_test(self):
        self.logo_frame.destroy()
        self.create_interface()
        self.start_speed_test()
    
    def create_interface(self):
        main_frame = tk.Frame(self.root, bg='#1e3a8a')
        main_frame.pack(expand=True, fill='both', padx=20, pady=20)
        title_label = tk.Label(main_frame, text="NetPulse Speed Test", font=('Arial', 20, 'bold'), fg='white', bg='#1e3a8a')
        title_label.pack(pady=10)
        self.wifi_label = tk.Label(main_frame, text="WiFi: Testing...", font=('Arial', 12), fg='white', bg='#1e3a8a')
        self.wifi_label.pack(pady=5)
        self.download_label = tk.Label(main_frame, text="Download: -- Mbps", font=('Arial', 14, 'bold'), fg='#90EE90', bg='#1e3a8a')
        self.download_label.pack(pady=10)
        self.upload_label = tk.Label(main_frame, text="Upload: -- Mbps", font=('Arial', 14, 'bold'), fg='#87CEEB', bg='#1e3a8a')
        self.upload_label.pack(pady=10)
        self.progress = ttk.Progressbar(main_frame, mode='indeterminate', length=300)
        self.progress.pack(pady=20)
        self.status_label = tk.Label(main_frame, text="Testing network speed...", font=('Arial', 10), fg='white', bg='#1e3a8a')
        self.status_label.pack()
        retest_btn = tk.Button(main_frame, text="Test Again", command=self.start_speed_test, font=('Arial', 12), bg='#2563eb', fg='white', padx=20, pady=5)
        retest_btn.pack(pady=10)
    
    def start_speed_test(self):
        self.progress.start()
        self.status_label.config(text="Testing network speed...")
        thread = threading.Thread(target=self.run_speed_test)
        thread.daemon = True
        thread.start()
    
    def run_speed_test(self):
        try:
            try:
                result = subprocess.check_output(["netsh", "wlan", "show", "interfaces"]).decode('utf-8')
                for line in result.split('\n'):
                    if "SSID" in line and "BSSID" not in line:
                        wifi_name = line.split(":")[1].strip()
                        break
                else:
                    wifi_name = "Connected Network"
            except:
                wifi_name = "Connected Network"
            
            self.root.after(0, lambda: self.wifi_label.config(text=f"WiFi: {wifi_name}"))
            
            st = speedtest.Speedtest()
            st.get_best_server()
            download_speed = st.download() / 1_000_000
            upload_speed = st.upload() / 1_000_000
            
            self.root.after(0, lambda: self.update_results(download_speed, upload_speed))
            
        except Exception as e:
            self.root.after(0, lambda: self.status_label.config(text=f"Error: {str(e)}"))
        finally:
            self.root.after(0, self.progress.stop)
    
    def update_results(self, download, upload):
        self.download_label.config(text=f"Download: {download:.2f} Mbps")
        self.upload_label.config(text=f"Upload: {upload:.2f} Mbps")
        self.status_label.config(text="Test completed!")
    
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = NetPulse()
    app.run()
