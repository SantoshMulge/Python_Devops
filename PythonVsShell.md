Python vs Shell vs YAML – DevOps Quick Patterns
Task	Python Approach	Shell Approach	YAML/Config Approach	Notes / When to Use
Check if process is running	subprocess.check_output(["pgrep", "-f", "nginx"])	pgrep nginx	N/A	Python for automation, shell for ad-hoc
Restart a service	subprocess.run(["systemctl","restart","nginx"])	systemctl restart nginx	N/A	Python preferred in scripts for logging/conditions
Read configuration	json.load(open("config.json"))	cat config.json	yaml.safe_load(open("config.yml"))	YAML for structured configs, JSON for APIs
Modify multiple config files	glob + yaml.safe_dump	sed	YAML	Python preferred for safe automated edits
Parse logs for errors	re.search + dict counting	`grep -i ERROR file.log	wc -l`	N/A
Disk / Memory usage	shutil.disk_usage("/")	df -h / free -m	N/A	Python scripts can trigger alerts automatically
Ping multiple servers	ThreadPoolExecutor + subprocess.run(["ping"])	for ip in list; do ping -c1 $ip; done	N/A	Python for parallel tasks, shell for simple loops
Trigger HTTP API	requests.get(url)	curl -s http://url	N/A	Python preferred in scripts, shell for one-off checks
S3 / Cloud resources	boto3 / azure sdk / google-cloud	aws s3 ls	N/A	Python SDK gives more control & error handling
Logging & Error Handling	logging + try-except	stdout/stderr redirection	N/A	Python allows structured logging and automated alerts
Cron Job / Scheduled Task	Python script (.py) with logging	Shell script (.sh)	N/A	Python preferred if task requires parsing, API calls, or alerts
Key Interview Takeaways

Python → Best for automation, API calls, parsing, cloud SDKs, complex loops, structured logging.

Shell → Quick ad-hoc commands, simple loops, system-level checks.

YAML/JSON → Configuration declarative storage, not execution.

Always be ready to explain why you chose Python over Shell for a script.

Hybrid Approach: Often you’ll use Python + Shell commands in scripts (subprocess), reading YAML/JSON configs for inputs.