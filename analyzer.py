from collections import Counter 
LOG_FILE = "sample_logs.txt"
THRESHOLD = 3
with open(LOG_FILE,"r") as file:
	logs = file.readlines()
failed_users = Counter()
successful = 0
failed = 0
for line in logs:
	parts = line.split()
	if len(parts) >= 3:
		if "login failed" in line:
			user = parts[1]
			failed_users[user] += 1
			failed += 1
		elif "login successful" in line:
			successful +=1
print ("===SECURITY LOG ANALYZER===")
print ("Total log entries:",len(logs))
print ("Successful logins:",successful)
print ("Failed login attempts:",failed)
print ("\nFailed attempts by user:")
for user, count in failed_users.items():
	print (f"{user}: {count}")
print ("===SECURITY ALERTS===")
alerts = []
for user, count in failed_users.items():
	if count >= THRESHOLD:
		message = (
			f"WARNING: {user} had {count} failed "
			"login attempts"
			)
		alerts.append(message)
		print (message)
if not alerts:
	print ("No repeated login failures detected.")
with open("security_report.txt","w") as report:
	report.write("SECURITY LOG ANALYSIS REPORT\n")
	report.write(f"Total entries: {len(logs)}\n")
	report.write(f"Successful logins: {successful}\n")
	report.write(f"Failed logins: {failed}\n")
	for alert in alerts:
		report.write(alert + "\n")
print ("\nReport saved to security_report.txt")
