#TODO: Create a letter using starting_letter.txt 
file=open ("Input/Letters/starting_letter.txt","+r")
content=file.read()
print(content)


#for each name in invited_names.txt
names= open("Input/Names/invited_names.txt","+r")
replace_names=names.readlines()
for i in replace_names:
    names_1=i.strip("\n")
    new_letter_script=content.replace("[name]",names_1)
    new_letter=open(f"Output/ReadyToSend/letter_to_{names_1}.txt","w")
    new_letter.write(new_letter_script)
    new_letter.close()


file.close()
names.close()

#Replace the [name] placeholder with the actual name.
#Save the letters in the folder "ReadyToSend".


    
#Hint1: This method will help you: https://www.w3schools.com/python/ref_file_readlines.asp
    #Hint2: This method will also help you: https://www.w3schools.com/python/ref_string_replace.asp
        #Hint3: This method will help you: https://www.w3schools.com/python/ref_string_strip.asp