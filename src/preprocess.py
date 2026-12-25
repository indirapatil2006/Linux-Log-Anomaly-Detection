
import re
import pandas as pd

# Location of the Linux log file
LOG_FILE = "data/Linux_2k.log"

# Store processed log records
records = []

# Read the log file
with open(LOG_FILE, "r", encoding="utf-8", errors="replace") as file:

    for line in file:

        line = line.strip()

        # Extract date, time, hostname, service, PID and message
        pattern = (
            r"^(\w{3}\s+\d+\s+)"
            r"(\d{2}:\d{2}:\d{2})\s+"
            r"(\S+)\s+"
            r"([^\s:\[]+)"
            r"(?:\[[0-9]+\])?:\s*"
            r"(.*)$"
        )

        match = re.match(pattern, line)

        if match:
            date, time, host, service, message = (
                match.group(1).strip(),
                match.group(2),
                match.group(3),
                match.group(4),
                match.group(5)
            )

            # Extract process ID when present
            pid_match = re.search(r"\[(\d+)\]", line)
            pid = pid_match.group(1) if pid_match else None

            records.append({
                "Date": date,
                "Time": time,
                "Host": host,
                "Service": service,
                "PID": pid,
                "Message": message
            })

# Convert records into a DataFrame
df = pd.DataFrame(records)

# Save processed data
df.to_csv("results/processed_linux_logs.csv", index=False)

# Display results
print("Log preprocessing completed!")
print("Total input records:", 1999)
print("Successfully processed:", len(df))
print("\nFirst five processed records:")
print(df.head())
