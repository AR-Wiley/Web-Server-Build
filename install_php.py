import os
import sys
import subprocess
import shutil
from datetime import datetime

log_path = "/var/log/SysAdmin-Logs"
update_file = "updates.log"
update_path = os.path.join(log_path,update_file)
install_file = "install.log"
install_path = os.path.join(log_path,install_file)
services_file = "services.log"
services_path = os.path.join(log_path,services_file)
file_paths = [update_path, install_path, services_path]

updates = ["dnf update -y","dnf upgrade -y","dnf dist-upgrade -y","dnf clean all","dnf autoremove -y"]
packages = ["php-mysql", "php-xml", "php-curl", "php-mbstring", "php-zip"]

def check_root():
    if os.getuid() != 0:
        print("This script must be run as root", file=sys.stderr)
        sys.exit(1)

def timestamp():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def validateLogPath(path):
    if not os.path.exists(path):
        try:
            os.makedirs(path)
        except Exception as e:
            print(f"An error has occured in creating log path: {e}")

def validateLogFile(path_lst):
    for i in path_lst:
        if not os.path.isfile(i):
            try:
                with open(i, "w") as f:
                    pass
            except Exception as e:
                print(f"An error has occurred in creating log file: {e}")
                                
def update(lst):
    for i in lst:
        command = ["bash", "-c", i]
        try:
            subprocess.run(command, check=True)
            current_time = timestamp()
            with open(update_path, "a") as f:
                f.write(f"{current_time} - Success: {i}\n")
            print(f"Success: {i}")
        except subprocess.CalledProcessError:
            current_time = timestamp()
            with open(update_path, "a") as f:
                f.write(f"{current_time} - Failed: {i}\n")
            print(f"Failed: {i}")

def install_php_packages(lst):
    for i in lst:
        command = ["dnf", "install", "-y"]
        try:
            subprocess.run(command, check=True)
            current_time = timestamp()
            with open(update_path, "a") as f:
                f.write(f"{current_time} - Success: {i}\n")
            print(f"Success: {i}")
        except subprocess.CalledProcessError:
            current_time = timestamp()
            with open(update_path, "a") as f:
                f.write(f"{current_time} - Failed: {i}\n")
            print(f"Failed: {i}")

def verify_php_fpm():
    check_active = ["systemctl", "is-active", "--quiet", "php*-fpm"]
    start_php = ["systemctl", "start", "php*-fpm"]
    enable_php = ["systemctl", "enable", "php*-fpm"]
    
    if subprocess.run(command, check=True):
        print("PHP is running")
    else:
        def start_php(command):
            try:
                subprocess.run(command, check=True)
                current_time = timestamp()
                with open(install_path, "a") as f:
                    f.write(f"{timestamp} - PHP servce has started.\n")
                print("PHP servce has started")
            except: subprocess.CalledProcessError:
                with open(install_path, "a") as f:
                    f.write(f"{timestamp} - PHP servce failed to start\n")
                print("Failed: PHP servce failed to start")
                
        def enable_php(command):
            try:
                subprocess.run(command, check=True)
                current_time = timestamp()
                with open(install_path, "a") as f:
                    f.write(f"{timestamp} - PHP servce has started.\n")
                print("PHP servce has started")
            except: subprocess.CalledProcessError:
                with open(install_path, "a") as f:
                    f.write(f"{timestamp} - PHP servce failed to start\n")
                print("Failed: PHP servce failed to start") 

        start_php(start_php)
        enable_php(enable_php)
                

def main():
    check_root()
    validateLogPath(log_path)
    validateLogFile(file_paths)
    update(updates)

    
    install_php = ["dnf", "install", "-y", "php", "--no-install-recommends", "php-cli", "php-fpm", "php-common"]
    if shutil.which("php") is not None:
            print("PHP is already installed.")
    try:
        subprocess.run(install_php, check=True)
        current_time = timestamp()
        with open(install_path, "a") as f:
            f.write(f"{timestamp} - Success: dnf install -y php\n")
        print(f"Success: Vim installed")
    except subprocess.CalledProcessError:
        current_time = timestamp()
        with open(install_path, "a") as f:
            f.write(f"{timestamp} - Failed: dnf install -y php\n")
        print(f"Failed: Vim installation")

    install_php_packages(packages)
    verify_php_fpm()


if __name__ == "__main__":
    main()
