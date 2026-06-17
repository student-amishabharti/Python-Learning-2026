LECTURE 5 : mUTABLE AND IMMUTABLE DATATYPES
--------------------------------------------

Mutable : jo change ho sakta hai
Immutable : jo change nahi ho sakta hai


ques1:- difference in powershell and cmd ?
-----
PowerShell aur CMD dono Windows ke tools hain jinhe commands run karne ke liye use kiya jata hai, lekin inmein kuch basic farq hain:

1. **Nature:** 
   - **CMD (Command Prompt):** Ye purana tool hai aur sirf text-based hota hai. Ye mostly simple tasks ya purani files (batch scripts) chalane ke liye best hai.
   - **PowerShell:** Ye modern hai aur 'object-based' hai. Iska matlab ye sirf text nahi, balki data objects ke saath kaam karta hai, jo isse zyada powerful aur complex banata hai.

2. **Capability:**
   - **CMD:** Iski limit thodi kam hoti hai. Ye basic file management aur system tasks tak hi limited hai.
   - **PowerShell:** Ye system administration aur automation ke liye design kiya gaya hai. Isme aap .NET framework ka use karke advanced scripts likh sakte hain aur poore OS ko control kar sakte hain.

3. **Use case:**
   - **CMD** ka use tab karein jab aapko chote-mote simple tasks ya purane system tools ke saath kaam karna ho.
   - **PowerShell** ka use tab karein jab aapko professional scripting, task automation, ya complex system management karni ho.

**Simple words mein:** CMD ek calculator jaisa hai (jo basic math karta hai), jabki PowerShell ek powerful computer jaisa hai (jo advanced operations aur automation kar sakta hai).


ques 2:- to ham kya powershell , terminals , or cmd me same chij kr sakte hai ?
------

Han, aap **PowerShell**, **CMD**, aur **Terminal** mein bahut saare basic tasks (jaise files check karna, folder navigation, ya program run karna) same tarike se kar sakte hain, lekin inke kaam karne ke tarike aur power mein bahut bada antar hai:

1. **Basic Commands (Common Ground):** Kaafi basic commands jaise `cd` (directory change karne ke liye), `dir` (files list karne ke liye), ya `cls` (screen clear karne ke liye) teeno mein lagbhag same ya similar kaam karti hain. Agar aapko bas simple file operations karne hain, toh aap kisi ka bhi use kar sakte hain.

2. **Complexity aur Power:** 
   - **CMD** sirf text par focus karta hai. Agar aapko complex automation ya system administration karni hai, toh CMD wahan thoda weak pad jata hai.
   - **PowerShell** kaafi advanced hai. Ye 'object-based' hai, iska matlab hai ki ye sirf text nahi, balki data objects ke saath khelta hai. Isse aap complex automation scripts likh sakte hain jo CMD mein impossible hai.

3. **Terminal kya hai?**
   - Terminal koi programming language ya shell nahi hai, ye sirf ek **'window' ya 'interface'** hai jahan aap CMD, PowerShell, ya Bash jaise shells ko run karte hain. Jaise 'Windows Terminal' mein aap tab bana kar ek sath PowerShell aur CMD dono khol sakte hain.

**Bottom Line:** Agar aapko sirf basic Python file run karni hai (jaise video mein dikhaya gaya hai), toh aap CMD, PowerShell ya Terminal—kisi ka bhi use kar sakte hain, sabme `python filename.py` command same chalegi. Lekin agar aapko professional-level automation karni hai, toh **PowerShell** ya **Terminal** ka use karna hi better hota hai.


