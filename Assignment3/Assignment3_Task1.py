
def Factorial(Number):
    """
    Function to calculate the factorial of a number
    :param Number: int Number for which factorial is to be calculated
    :return: int  Factorial of Number
    """
    if(Number ==1):
        return 1
    else:
        return Number * Factorial(Number-1)

if __name__ == '__main__':
    Number = int(input('Enter a number: ' ))
    print(f'Factorial of {Number} is {Factorial(Number)}')
