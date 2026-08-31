import transfer_manager as tm
print("Welcome to console beam it! Type send  to send a file,    receive to receive a file.");
while(True):
    command = input("enter a command")
    command = command.strip()
    command = command.lower()
    if(command == "send"):
        tm.send()
    elif(command == "receive"):
        url = input("enter the URL to receive the file from.")
        tm.receive(url)
    elif(command == "exit" or command == "quit"):
        print("exiting...")
        quit()
    else:
        print("invalid command.")