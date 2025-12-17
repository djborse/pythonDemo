import os
try:
    if(os.path.exists("output.txt")):
        os.remove("output.txt")
    fh = open("output.txt",'at')
    line1 = input("Please the text to write to the File: ")
    fh.writelines(line1)
    fh.writelines("\n")
    line2 = input("Enter additional text to append: ")
    fh.writelines(line2)
    fh.writelines("\n")
    fh.close()
    fh2 = open("output.txt","rt")
    content = fh2.read()
    print(f"The final content of 'output.txt':\n {content}")
except Exception as ex:
    print(f"Exception: Error for writing to  'output.txt', message: {ex}")