def upper_case(sentence):
    
    result = " "
    count=0
    for letter in sentence:
        ascii_value_of_lower_letter= ord(letter)
        if ascii_value_of_lower_letter<97 or ascii_value_of_lower_letter>122:
            ascii_value_of_upper_case_letter = ascii_value_of_lower_letter
        else:
            ascii_value_of_upper_case_letter= ascii_value_of_lower_letter - 32
        upper_case_letter = chr(ascii_value_of_upper_case_letter)
        result += upper_case_letter   
        if sentence[count] ==" ":
            result+= " " 
        count+=1                      
    return f"The upper case is: {result}"
        
sentence = input("Type a sentence: ")
print(upper_case(sentence))



