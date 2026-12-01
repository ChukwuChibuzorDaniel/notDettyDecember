import java.util.Arrays;
import java.util.Scanner;

public class DayOneBreakfast{

  public static String upperCase(String sentence){
    String result = " ";
    int ascii_value_of_upper_case_letter=0;
    int ascii_value_of_lower_letter=0;
    
    for(int index=0; index<sentence.length(); index++){
    char letter = sentence.charAt(index);
    ascii_value_of_lower_letter= (int) letter;
    if(ascii_value_of_lower_letter<97||ascii_value_of_lower_letter>122){
    ascii_value_of_upper_case_letter = ascii_value_of_lower_letter;
    }
    else{
    ascii_value_of_upper_case_letter= ascii_value_of_lower_letter - 32;
    }
    char upper_case_letter = (char)ascii_value_of_upper_case_letter;
    result += upper_case_letter;
    }
    System.out.print(result);
    return result;
    }
    
  
  
  
  public static void main(String[] args){
    Scanner input = new Scanner(System.in);
    
    System.out.print("Type a sentence: ");
    String sentence = input.nextLine();
    
    upperCase(sentence);
    
    }
    }
    

//if(sentence.charAt(index) ==' '){
    //result+= " ";
    //}
