from pybeamit import JustBeamIt
def send(path):
    j = JustBeamIt(path)
    link = j.tokenise()
    print("Send this link to the person you want to share the file with.")
    print(link)
    j.wait()
    print("transfer started.")
    j.transfer()
    print("transfer completed.")
def receive(url,path):
    j = JustBeamIt()
    print("starting download for "+path)
    j.download(url,path)
    print("download completed.")