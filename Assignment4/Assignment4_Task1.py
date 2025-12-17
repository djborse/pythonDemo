from os import path
try:
    if(path.exists("sample.txt")):

        fh = open("sample.txt","rt")
        i=1

        for line in fh:
            print(f"Line {i}: {line}")
            i+=1
        fh.close()
    else:
        print("Error: The file 'sample.txt' was not found")
except FileNotFoundError as ex:
    print("Exception: The file 'sample.txt' was not found")