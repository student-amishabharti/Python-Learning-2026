input_str = "teetershfsfsd"
for char in input_str:
    print(char) #yaha per ye line sirf ye check krne ya batane k liye likha gya hai taki pata chal sake ki break k baad loop stop ho gya hai.
    if input_str.count(char) == 1:
        print("char is:", char) 
        break


 
# break lagane k baad sirf 1st non repeated character mila nhi to or bhi mil rha tha jaise r, h, d


# break me apka loop pura khatam ho jata hai , continue me sirf ak iteration skip hota hai


# yaha loop pure pure string me lga hai hame  sirf ak character chahiye jo first time aaye or non repeated ho isliye ham break ka use kiye hai, nhi to wo aage me bhi loop chalaya pure string me chahe hame ans mil hi kyu na gya ho

