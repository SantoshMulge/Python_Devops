Python for DevOps – 4 Years Experience Interview Prep Sheet
1. Check if a process is running

Task: Write a Python script to check if a process (e.g., nginx) is running and print a message.

import subprocess

process_name = "nginx"
try:
    output = subprocess.check_output(["pgrep", "-f", process_name])
    print(f"{process_name} is running with PID(s): {output.decode().strip()}")
except subprocess.CalledProcessError:
    print(f"{process_name} is NOT running")


✅ Key points: subprocess, handling exceptions, parsing output.

2. Read and parse JSON config

Task: Load a JSON config file and print enabled services.

import json

with open("/etc/app/config.json") as f:
    config = json.load(f)

enabled_services = [s for s, v in config.items() if v.get("enabled")]
print("Enabled services:", enabled_services)


✅ Key points: JSON parsing, list comprehension.

3. Modify YAML configuration

Task: Update a key in multiple YAML files under /etc/app/.

import yaml, glob

for file in glob.glob("/etc/app/*.yml"):
    with open(file) as f:
        config = yaml.safe_load(f)
    config['enabled'] = True
    with open(file, 'w') as f:
        yaml.safe_dump(config, f)


✅ Key points: yaml module, glob, file writing.

4. Automate disk usage alert

Task: Send alert if disk usage exceeds 80%.

import shutil

total, used, free = shutil.disk_usage("/")
percent_used = (used / total) * 100

if percent_used > 80:
    print(f"Disk usage alert! {percent_used:.2f}% used")


✅ Key points: shutil.disk_usage, simple calculation, conditional alert.

5. Parse log file for errors

Task: Count occurrences of each error type in /var/log/app.log.

errors = {}
with open("/var/log/app.log") as f:
    for line in f:
        if "ERROR" in line:
            error_type = line.split()[2]  # assume 3rd word
            errors[error_type] = errors.get(error_type, 0) + 1
print(errors)


✅ Key points: string parsing, dict counting.

6. Run shell commands safely

Task: List files in /opt/app using Python.

import subprocess

try:
    result = subprocess.run(["ls", "-l", "/opt/app"], capture_output=True, text=True)
    print(result.stdout)
except Exception as e:
    print("Command failed:", e)


✅ Key points: subprocess.run, error handling, capturing output.

7. Automate AWS S3 bucket listing

Task: List all S3 buckets using boto3.

import boto3

s3 = boto3.client('s3')
for bucket in s3.list_buckets()['Buckets']:
    print(bucket['Name'])


✅ Key points: AWS SDK, iterating API results.

8. Send HTTP request

Task: Check the health of a service via HTTP.

import requests

url = "http://localhost:8080/health"
try:
    response = requests.get(url, timeout=5)
    if response.status_code == 200:
        print("Service is healthy")
    else:
        print("Service returned status", response.status_code)
except requests.exceptions.RequestException as e:
    print("Service check failed:", e)


✅ Key points: requests, handling exceptions, status check.

9. Restart a service if down

Task: Restart nginx if it’s not running.

import subprocess

process_name = "nginx"
try:
    subprocess.check_output(["pgrep", "-f", process_name])
    print(f"{process_name} is running")
except subprocess.CalledProcessError:
    print(f"{process_name} not running, restarting...")
    subprocess.run(["sudo", "systemctl", "restart", process_name])


✅ Key points: automation, conditional logic, shell interaction.

10. Parallel task execution

Task: Ping multiple servers in parallel.

import subprocess
from concurrent.futures import ThreadPoolExecutor

servers = ["8.8.8.8", "1.1.1.1"]

def ping(server):
    result = subprocess.run(["ping", "-c", "1", server], capture_output=True)
    return server, result.returncode == 0

with ThreadPoolExecutor() as executor:
    for server, status in executor.map(ping, servers):
        print(f"{server} is {'UP' if status else 'DOWN'}")


✅ Key points: ThreadPoolExecutor, parallelism, subprocess.

Key Takeaways for Interviews

Always focus on automation and problem-solving, not deep algorithms.

Be ready to explain why you used a particular module or approach.

Most questions will revolve around:

Logs, configs, cloud, and system automation

Conditional logic, error handling, and monitoring

If you want, I can also make a condensed “1-page Python cheat sheet” with commands, modules, and code patterns that will cover 90% of DevOps Python interviews. It’s super handy to memorize before interviews.

Do you want me to make that cheat sheet?

yes

Perfect! Here’s a 1-page Python DevOps Cheat Sheet tailored for ~4-year experience interviews. This covers 90% of what interviewers expect — modules, commands, and common patterns.

Python DevOps Cheat Sheet (4 Years Experience)
1. Basic Python
# Variables & Data types
x = 10          # int
name = "app"    # str
items = [1,2,3] # list
config = {"a":1}# dict

# Loops & condition
for i in items:
    if i>2:
        print(i)

2. File & Directory Handling
import os, glob, shutil

# List files
print(os.listdir("/opt/app"))

# Make dirs if not exist
os.makedirs("/opt/app/logs", exist_ok=True)

# Read all yaml files
for file in glob.glob("/etc/app/*.yml"):
    print(file)

# Copy files
shutil.copy("source.txt", "dest.txt")

3. Shell & Process Automation
import subprocess

# Run shell command
subprocess.run(["ls","-l"], capture_output=True, text=True)

# Capture output
output = subprocess.check_output(["df","-h"]).decode()
print(output)

# Check process running
try:
    subprocess.check_output(["pgrep", "-f", "nginx"])
except subprocess.CalledProcessError:
    print("nginx not running")

4. Logging & Exception Handling
import logging

logging.basicConfig(level=logging.INFO)
try:
    with open("config.yml") as f:
        data = f.read()
except FileNotFoundError as e:
    logging.error(f"File missing: {e}")

5. JSON & YAML Parsing
import json, yaml

# JSON
config = json.load(open("config.json"))
print(config["enabled"])

# YAML
cfg = yaml.safe_load(open("config.yml"))
cfg["enabled"] = True
yaml.safe_dump(cfg, open("config.yml", "w"))

6. REST API Calls
import requests

r = requests.get("http://localhost:8080/health", timeout=5)
if r.status_code==200:
    print("Service healthy")

7. AWS Automation
import boto3

s3 = boto3.client('s3')
for bucket in s3.list_buckets()['Buckets']:
    print(bucket['Name'])

8. Regex (Log Parsing)
import re

line = "2026-01-30 ERROR nginx failed"
m = re.search(r'ERROR (\w+)', line)
if m: print(m.group(1))

9. Parallel Execution
from concurrent.futures import ThreadPoolExecutor
import subprocess

servers = ["8.8.8.8","1.1.1.1"]

def ping(server):
    return server, subprocess.run(["ping","-c","1",server]).returncode==0

with ThreadPoolExecutor() as ex:
    for server,status in ex.map(ping,servers):
        print(server, "UP" if status else "DOWN")

10. Common DevOps Patterns
Task	Python Tip
Check process	pgrep + subprocess
Restart service	systemctl restart
Read config	json or yaml
Modify multiple files	glob + loop
Disk/Memory check	shutil.disk_usage
CI/CD Automation	requests / cloud SDKs (boto3)
Error Handling	try-except, logging
Parallel tasks	ThreadPoolExecutor
Logs parsing	re + dict counting
Cron job script	Standalone Python + logging
Tips for Interview

Show real examples: parsing logs, automating deployments, cloud SDK usage.

Explain why you chose a module or approach.

Focus on automation & reliability, not fancy algorithms.

Use functions to make scripts reusable and clean.