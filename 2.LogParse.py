errors = {}
with open('/var/log/app.log') as f:
    for line in f:
        if "ERROR" in line:
            service = line.split()[2]  # assuming 3rd word is service name
            errors[service] = errors.get(service, 0) + 1
print(errors)