from pathlib import Path
file_path = Path("C:/Users/Ritvik/Desktop/PythonForDevOps/PythonforMonitoring/Day2/app.log")

#Path is used to open the file with given path


def read_log_file(path):
    return Path(path).read_text(encoding='utf-8')

LEVELS = ["INFO", "WARNING", "ERROR"]
def count_log_entries(log_content):
    counter={
        "INFO": 0,
        "WARNING": 0,
        "ERROR": 0

    }
    for i in log_content.splitlines():
        tokens = i.split(" ")
        for level in LEVELS:
            if level in tokens:
                counter[level] += 1
    return counter


log_content = read_log_file(file_path)
log_counts = count_log_entries(log_content)
print(f"Log counts: {log_counts}")