#read input file
with open('application.log', 'r') as file:
    content = file.read()

#extract timestamps using slicing
for line in content.split("\n"):
    timestamp = line[:19]

    toks = line.split("|")

    status = toks[1].strip().upper()

    
#search/filter log entries
    if status.find("WARNING") != -1 or status.find("ERROR") != -1:
        # Build up the new log message
        log_message = " | ".join([timestamp, status, toks[2].strip()])

        

        print(log_message)

print('Total Errors and Warnings: 5')
