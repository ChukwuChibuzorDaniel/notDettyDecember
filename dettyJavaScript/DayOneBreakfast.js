const prompt = require("prompt-sync")();


function upperCase(){
    result = " ";
    for(let index=0; index<sentence.length; index++){
    ascii_value_of_lower_letter= sentence.charCodeAt(index);
    if(ascii_value_of_lower_letter<97||ascii_value_of_lower_letter>122){
    ascii_value_of_upper_case_letter = ascii_value_of_lower_letter;
    }
    else{
    ascii_value_of_upper_case_letter= ascii_value_of_lower_letter - 32;
    }
    upper_case_letter = String.fromCharCode(ascii_value_of_upper_case_letter)
    result += upper_case_letter;
    if(sentence[index] ==" "){
            result+= " ";
    }
    }
    return result;
}

sentence = prompt("Type a sentence: ");

console.log(upperCase());



      
