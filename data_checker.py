import psutil
import time

# Mock data limit in MB
DATA_LIMIT_MB = 1000 
START_BYTES = psutil.net_io_counters().bytes_recv + psutil.net_io_counters().bytes_sent

def get_used_data_mb():
    current_bytes = psutil.net_io_counters().bytes_recv + psutil.net_io_counters().bytes_sent
    used_bytes = current_bytes - START_BYTES
    return used_bytes / (1024 * 1024)

def is_data_available():
    return get_used_data_mb() < DATA_LIMIT_MB

def reset_counter():
    global START_BYTES
    START_BYTES = psutil.net_io_counters().bytes_recv + psutil.net_io_counters().bytes_sent
