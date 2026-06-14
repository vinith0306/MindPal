import subprocess
import re
import os
import time

PORTS = [8000, 8001, 8002, 5173]

def kill_port(port):
    print(f"Checking Port {port}...")
    try:
        # Run netstat to find PID
        # netstat -aon returns lines like: "  TCP    0.0.0.0:8000           0.0.0.0:0              LISTENING       1234"
        result = subprocess.run(["netstat", "-aon"], capture_output=True, text=True)
        lines = result.stdout.splitlines()
        
        pids = set()
        for line in lines:
            if f":{port}" in line and "LISTENING" in line:
                parts = line.split()
                # PID is usually the last column
                pid = parts[-1]
                if pid.isdigit() and pid != "0":
                    pids.add(pid)
        
        if not pids:
            print(f"  Port {port} is free.")
            return

        for pid in pids:
            print(f"  Killing PID {pid} on port {port}...")
            # Use taskkill /F /PID <pid>
            tk_res = subprocess.run(["taskkill", "/F", "/PID", pid], capture_output=True, text=True)
            print(f"  Taskkill Output: {tk_res.stdout} {tk_res.stderr}")
            
    except Exception as e:
        print(f"  Error checking port {port}: {e}")

if __name__ == "__main__":
    print("--- STARTING PORT CLEANUP ---")
    for port in PORTS:
        kill_port(port)
    print("--- CLEANUP COMPLETE ---")
    # Small delay to allow OS to release sockets
    time.sleep(1)
