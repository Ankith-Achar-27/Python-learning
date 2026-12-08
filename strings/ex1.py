phrase = "sheru bhai.!"

print(phrase.upper()) #SHERU BHAI.!
print(phrase.lower()) #sheru bhai.!
print(phrase.capitalize()) #Sheru bhai.!
print(phrase.title()) #Sheru Bhai.!

print(phrase.strip("!.")) #sheru bhai
print(phrase.replace("sheru", "Sheru")) #Sheru bhai.!
print(phrase.split(" ")) #['sheru', 'bhai.!']

print("sheru" in phrase) #True
print("bhai" in phrase) #True
print("hello" in phrase) #False
print(phrase.replace(phrase[0:1], "B"))  #Bheru bhai.!
print(phrase.replace(phrase[0:5], "Bunty"))  #Bunty bhai.!

print(phrase.title() + " is so cool!") #Sheru Bhai.! is so cool!
print(phrase.title() + " is so cool!" + " " + phrase.upper() + " is also cool!") #Sheru Bhai.! is so cool! SHERU BHAI.! is also cool!
print(len(phrase)) #13
