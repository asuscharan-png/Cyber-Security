#log file analsis
with open (r"Users/karth/Downloads/Android_2k.log","r") as files:
    for line in files:
        if "1702" in line:
            print(line)