import psutil

print(psutil.__doc__)
# for proc in psutil.process_iter(['pid', 'name']):
    # print(proc.info)
# for i in range(5):
#     print(psutil.cpu_percent(interval=2))

cpu_percent=psutil.cpu_percent(interval=1)
memory=psutil.virtual_memory()
disk=psutil.disk_usage('/')
def get_system_info():
    return {
        'cpu_percent': cpu_percent,
        'memory': memory,
        'disk': disk
    }
