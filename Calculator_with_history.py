# calculator with history
# pseduo code

'''
1. Start the program
2. Define the name of the history file(e.g: history.txt)
3. Loop (while True)
        a. Ask the user to enter a calculation equation (like 8 + 6 ) or a command (history,clear,exist)
        b. if user enters "exit"
            i)print goodbye message
            ii)break the loop 

        c. if user enters "histiry"
            i) Open history.txt file 
            ii) if file exits and not empty ,print each line 
            iii) if file doesn't exist or is empty, print "no history found"
            iv) continue to the next LookupError

        d.if users enter "clear" 
            i)open the history file and overwrite it with nothing (empty it)
            ii)print "history cleared"
            iii)continue to the next loop 

        e.otherwise(assume user entered a calculation)
            i)try to parse the input to get the numbers and the operator (you can split the input by space e.g."8 + 6")
            ii)if input is not valid ,print "Invalid input" and continue
            iii)perform the calculation using if/elif:
                   if +,add
                   if -, subtract
                   if *,multiply
                   if /,divide(and check for divide by zero)
            iv) show the result to the user
            v) write the calculation and result to the histy.txt file
4. End the program         
                   
'''

History_file="history.txt"

def show_history():
    file=open(History_file,'r')
    lines=file.readlines()
    if(len(lines)==0):
         print("History not found")
    else:
         for line in reversed(lines):
              print(line.strip())
    file.close()

def clear_history():
    file=open(History_file,'r')
    file.close()
    print("History cleared")

def save_to_history(equation,result):
    file=open(History_file,'a')
    file.write(equation + "=" + str(result) + "\n")
    file.close()

def calculate(user_input):
    parts=user_input.split()
    if len(parts) !=3:
        print("Invalid input . Use format operator number(e.g. 8 + 6) ")
    else:
        num1=float(parts[0])
        oper=parts[1]
        num2=float(parts[2])
          
        match oper:
            case "+":
                result=num1+num2
            case "-":
                result=num1-num2
            case "*":
                result=num1*num2
            case "/":
                if num2==0:
                    print("Can not divide by zero ")
                    return
                result=num1/num2 
            case "_":
                print("Invalid operator .  USE ONLY +,-,*,/ .")
        result=int(result)
        print("Result :",result)
        save_to_history(user_input,result)

def main():
    print("---Simple Calculator (type history, clear or ext)") 
    while True:
        user_input=input("Enter calculation(+,-,*,/) or command(history,clear or exit)")
        if user_input=="exit":
            print("Goodbye")
            break
        elif user_input == "history":
            show_history()
        elif user_input == "clear":
            clear_history()
        else:
             calculate(user_input)
    
main()



#--------------------------add i)different type equ without saying input with space seperated and
                                #delete last n line when user gives number
                                #delete first n line when user give number
                                