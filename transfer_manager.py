from pybeamit import JustBeamIt
def send():
    path = get_path()
    j = JustBeamIt(path)
    link = j.tokenise()
    print("Send this link to the person you want to share the file with.")
    print(link)
    j.wait()
    print("transfer started.")
    j.transfer()
    print("transfer completed.")
def receive(url):
    j = JustBeamIt()
    path = get_path()
    print("starting download for "+path)
    j.download(url,path)
    print("download completed.")
def get_path():
    path = input("enter the file path")
    return path