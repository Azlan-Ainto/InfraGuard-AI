import platform
import socket
import sys
from datetime import datetime, timezone

def main() -> None:
    print("="*50)
    print("INFRAGUARD AI v.0.0.")
    print("Enterprise Infrastructure Monitoring")
    print("="*50)

    # Chostname

    hostname = socket.gethostname()

    # operating system(os) version

    os_version = platform.release()

    #machine architecture
    machine_architecture = platform.machine()

    # python version
    python_version = sys.version

    # current date and time in UTC
    current_datetime_utc = datetime.now(timezone.utc)

    # print system information
    
    print(f"Hostname: {hostname}")
    print(f"Operating System Version: {os_version}")
    print(f"Machine Architecture: {machine_architecture}")
    print(f"Python Version: {python_version}")
    print(f"Current Date and Time (UTC): {current_datetime_utc}")




if __name__ == "__main__":

    main()
