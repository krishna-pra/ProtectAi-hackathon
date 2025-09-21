import time
import threading

def continuous_monitoring(image_id, interval=3600, callback=None):
    def monitor():
        while True:
            # Call n8n workflow or API to check image
            if callback:
                callback(image_id)
            time.sleep(interval)
    thread = threading.Thread(target=monitor)
    thread.start()
