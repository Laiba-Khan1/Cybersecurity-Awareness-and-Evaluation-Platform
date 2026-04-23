import sqlite3

conn = sqlite3.connect("database/app.db")
c = conn.cursor()

quiz_questions = [

# ================= MODULE 1 — PHISHING AWARENESS =================

{
"module_id":1,"difficulty":"easy","correct_option":"A",
"question":"What is the primary goal of a phishing attack?",
"options":{"A":"To steal personal information","B":"To improve computer performance","C":"To update antivirus software","D":"To delete old files"}
},
{
"module_id":1,"difficulty":"easy","correct_option":"C",
"question":"Which of these is an example of smishing?",
"options":{"A":"A fake website asking for login credentials","B":"A suspicious email claiming account breach","C":"A text message claiming a parcel is on hold","D":"A phone call from IT support"}
},
{
"module_id":1,"difficulty":"medium","correct_option":"A",
"question":"Spear phishing differs from regular phishing because it:",
"options":{"A":"Targets a specific individual or organization","B":"Uses SMS instead of email","C":"Only attacks computers","D":"Requires malware installation"}
},
{
"module_id":1,"difficulty":"easy","correct_option":"A",
"question":"Which red flag indicates a phishing email?",
"options":{"A":"Misspelled email address","B":"Personalized greeting","C":"Official company logo","D":"Proper grammar"}
},
{
"module_id":1,"difficulty":"medium","correct_option":"A",
"question":"Phishing primarily exploits which human traits?",
"options":{"A":"Curiosity, fear, trust","B":"Intelligence only","C":"Memory skills","D":"Typing speed"}
},
{
"module_id":1,"difficulty":"easy","correct_option":"B",
"question":"Which of the following is a safe practice against phishing?",
"options":{"A":"Click every link quickly","B":"Verify sender email addresses","C":"Share OTP with support staff","D":"Ignore all antivirus updates"}
},
{
"module_id":1,"difficulty":"medium","correct_option":"B",
"question":"Vishing refers to:",
"options":{"A":"Phishing via email","B":"Phishing via phone calls","C":"Phishing via social media","D":"Phishing via malware downloads"}
},
{
"module_id":1,"difficulty":"medium","correct_option":"A",
"question":"Why does phishing often succeed even on educated users?",
"options":{"A":"Users are rushed or distracted","B":"Users lack antivirus","C":"Attackers use strong encryption","D":"Emails are always encrypted"}
},
{
"module_id":1,"difficulty":"easy","correct_option":"B",
"question":"A phishing email contains a shortened URL. What should you do?",
"options":{"A":"Click it immediately","B":"Hover to check actual link","C":"Reply to the sender","D":"Forward to friends"}
},
{
"module_id":1,"difficulty":"medium","correct_option":"A",
"question":"Which real-world consequence is most associated with phishing?",
"options":{"A":"Data breaches and financial fraud","B":"Faster internet speed","C":"Better antivirus performance","D":"Automatic software updates"}
},
{
"module_id":1,"difficulty":"medium","correct_option":"B",
"question":"What type of phishing is highly targeted using personal info?",
"options":{"A":"Email Phishing","B":"Spear Phishing","C":"Smishing","D":"Vishing"}
},
{
"module_id":1,"difficulty":"easy","correct_option":"B",
"question":"Which of these is NOT a phishing red flag?",
"options":{"A":"Urgent warnings","B":"Correct spelling","C":"Requests for passwords","D":"Suspicious attachments"}
},
{
"module_id":1,"difficulty":"medium","correct_option":"A",
"question":"Multi-factor authentication helps prevent phishing because:",
"options":{"A":"It requires an additional verification step","B":"It removes all emails","C":"It blocks all pop-ups","D":"It scans for malware"}
},
{
"module_id":1,"difficulty":"medium","correct_option":"C",
"question":"A fake website mimicking a bank to steal credentials is an example of:",
"options":{"A":"Vishing","B":"Smishing","C":"Website phishing","D":"Tailgating"}
},
{
"module_id":1,"difficulty":"easy","correct_option":"A",
"question":"Hovering over links before clicking helps to:",
"options":{"A":"Reveal the actual URL","B":"Speed up downloads","C":"Encrypt emails","D":"Authenticate users automatically"}
},
{
"module_id":1,"difficulty":"hard","correct_option":"A",
"question":"Phishing can cause corporate espionage. This refers to:",
"options":{"A":"Unauthorized access to company secrets","B":"Faster employee training","C":"Updating antivirus systems","D":"Hiring IT staff"}
},
{
"module_id":1,"difficulty":"hard","correct_option":"C",
"question":"Which method is NOT typically used in phishing?",
"options":{"A":"Email attachments with malware","B":"Phone calls pretending to be support","C":"Safe browsing with HTTPS","D":"Fake SMS messages"}
},
{
"module_id":1,"difficulty":"medium","correct_option":"A",
"question":"A sudden message saying 'You won a prize! Click now' is exploiting:",
"options":{"A":"Urgency and curiosity","B":"Memory","C":"Typing skills","D":"System vulnerabilities"}
},

# ================= MODULE 2 — PASSWORD SECURITY =================

{
"module_id":2,"difficulty":"easy","correct_option":"A",
"question":"Why are strong passwords important?",
"options":{"A":"They prevent unauthorized access to accounts","B":"They make your computer faster","C":"They reduce internet data usage","D":"They automatically update software"}
},
{
"module_id":2,"difficulty":"easy","correct_option":"B",
"question":"Which of these is a strong password?",
"options":{"A":"Laiba123","B":"T!9xR@q7#M$z","C":"password","D":"123456"}
},
{
"module_id":2,"difficulty":"easy","correct_option":"A",
"question":"A password manager helps you to:",
"options":{"A":"Store and generate strong passwords","B":"Hack other accounts","C":"Send phishing emails","D":"Encrypt your internet connection"}
},
{
"module_id":2,"difficulty":"medium","correct_option":"A",
"question":"Which attack tries every possible password combination?",
"options":{"A":"Brute force attack","B":"Phishing","C":"Smishing","D":"Tailgating"}
},
{
"module_id":2,"difficulty":"medium","correct_option":"A",
"question":"Credential stuffing refers to:",
"options":{"A":"Using leaked passwords on multiple sites","B":"Guessing passwords manually","C":"Encrypting passwords","D":"Deleting passwords"}
},
{
"module_id":2,"difficulty":"easy","correct_option":"A",
"question":"Which practice is NOT recommended for password security?",
"options":{"A":"Using the same password on multiple accounts","B":"Enabling multi-factor authentication","C":"Using a password manager","D":"Creating long and complex passwords"}
},
{
"module_id":2,"difficulty":"medium","correct_option":"B",
"question":"How long should a strong password typically be?",
"options":{"A":"6–8 characters","B":"12–16 characters","C":"Less than 5 characters","D":"Exactly 10 characters"}
},
{
"module_id":2,"difficulty":"medium","correct_option":"A",
"question":"A dictionary attack works by:",
"options":{"A":"Trying words from a precompiled list","B":"Calling users for passwords","C":"Clicking phishing links","D":"Infecting USB drives"}
},
{
"module_id":2,"difficulty":"medium","correct_option":"A",
"question":"Multi-factor authentication adds security by:",
"options":{"A":"Requiring an extra verification step","B":"Changing passwords automatically","C":"Encrypting files","D":"Updating antivirus"}
},
{
"module_id":2,"difficulty":"medium","correct_option":"A",
"question":"Why should passwords avoid dictionary words?",
"options":{"A":"They are easily guessed in attacks","B":"They take too long to type","C":"They are hard to remember","D":"They slow down the system"}
},
{
"module_id":2,"difficulty":"easy","correct_option":"A",
"question":"Which of the following is a good password practice?",
"options":{"A":"Using unique passwords for every account","B":"Sharing passwords with friends","C":"Writing passwords on sticky notes","D":"Using 'password' for convenience"}
},
{
"module_id":2,"difficulty":"medium","correct_option":"A",
"question":"After a data breach, what should you do?",
"options":{"A":"Change your passwords immediately","B":"Ignore it if it doesn’t affect you","C":"Use the same password again","D":"Uninstall antivirus"}
},
{
"module_id":2,"difficulty":"easy","correct_option":"A",
"question":"Which tool can generate and store passwords securely?",
"options":{"A":"Bitwarden","B":"WordPad","C":"Notepad","D":"MS Paint"}
},
{
"module_id":2,"difficulty":"hard","correct_option":"A",
"question":"Over 80% of data breaches are linked to:",
"options":{"A":"Weak or reused passwords","B":"Malware-free systems","C":"Fast internet","D":"Updated browsers"}
},

# ================= MODULE 3 — SOCIAL ENGINEERING =================

{
"module_id":3,"difficulty":"easy","correct_option":"A",
"question":"What is social engineering in cybersecurity?",
"options":{
"A":"Manipulating people to reveal confidential information",
"B":"Hacking computer systems directly",
"C":"Installing antivirus software",
"D":"Encrypting emails"}
},
{
"module_id":3,"difficulty":"medium","correct_option":"A",
"question":"Pretexting is:",
"options":{
"A":"Creating a fake identity and scenario to gain trust",
"B":"Sending malware via email",
"C":"Stealing physical devices",
"D":"Updating software without permission"}
},
{
"module_id":3,"difficulty":"medium","correct_option":"A",
"question":"Baiting involves:",
"options":{
"A":"Offering something attractive that contains malware",
"B":"Phishing via email",
"C":"Following someone physically",
"D":"Encrypting files"}
},
{
"module_id":3,"difficulty":"medium","correct_option":"A",
"question":"Tailgating in social engineering means:",
"options":{
"A":"Physically following authorized people into restricted areas",
"B":"Sending fake emails",
"C":"Installing keyloggers",
"D":"Sharing passwords"}
},
{
"module_id":3,"difficulty":"medium","correct_option":"A",
"question":"Impersonation in social engineering refers to:",
"options":{
"A":"Pretending to be a trusted authority",
"B":"Writing complex passwords",
"C":"Updating antivirus software",
"D":"Encrypting communication"}
},
{
"module_id":3,"difficulty":"easy","correct_option":"A",
"question":"Which human trait is often exploited in social engineering?",
"options":{
"A":"Trust and fear",
"B":"Typing speed",
"C":"Memory retention",
"D":"Graphic skills"}
},
{
"module_id":3,"difficulty":"easy","correct_option":"A",
"question":"A common defense against social engineering is:",
"options":{
"A":"Verifying identities before sharing information",
"B":"Ignoring all security warnings",
"C":"Clicking links immediately",
"D":"Sharing OTPs freely"}
},
{
"module_id":3,"difficulty":"medium","correct_option":"A",
"question":"Why is user awareness critical in preventing social engineering attacks?",
"options":{
"A":"Technology alone cannot stop human manipulation",
"B":"Awareness slows down the computer",
"C":"It replaces antivirus software",
"D":"It prevents software updates"}
},
{
"module_id":3,"difficulty":"medium","correct_option":"A",
"question":"Which scenario is an example of baiting?",
"options":{
"A":"Free USB drive containing malware offered to employees",
"B":"Email claiming account breach",
"C":"Phone call pretending to be IT support",
"D":"Clicking safe HTTPS link"}
},
{
"module_id":3,"difficulty":"easy","correct_option":"A",
"question":"What is the primary goal of social engineering attacks?",
"options":{
"A":"Obtain sensitive information from humans",
"B":"Increase internet speed",
"C":"Install updates automatically",
"D":"Encrypt files on the computer"}
},
{
"module_id":3,"difficulty":"hard","correct_option":"A",
"question":"Pretexting attacks are most effective when:",
"options":{
"A":"The attacker has researched the victim beforehand",
"B":"Random emails are sent",
"C":"Software is outdated",
"D":"The internet is slow"}
},
{
"module_id":3,"difficulty":"medium","correct_option":"A",
"question":"Which psychological tactic is commonly used by social engineers?",
"options":{
"A":"Authority and urgency",
"B":"Installing antivirus",
"C":"Updating software",
"D":"Encrypting passwords"}
},
{
"module_id":3,"difficulty":"easy","correct_option":"A",
"question":"Reporting suspicious behavior helps because:",
"options":{
"A":"It prevents attacks from spreading",
"B":"It speeds up the computer",
"C":"It increases storage",
"D":"It changes passwords automatically"}
},
{
"module_id":3,"difficulty":"hard","correct_option":"A",
"question":"Technology fails when humans are fooled. The strongest defense is:",
"options":{
"A":"User awareness and training",
"B":"Faster internet",
"C":"Longer passwords only",
"D":"Updating browsers"}
},

# ================= MODULE 4 — SAFE BROWSING =================

{
"module_id":4,"difficulty":"easy","correct_option":"A",
"question":"What does safe browsing mean?",
"options":{
"A":"Using the internet to avoid online threats",
"B":"Visiting only social media sites",
"C":"Downloading any software freely",
"D":"Ignoring browser warnings"}
},
{
"module_id":4,"difficulty":"easy","correct_option":"A",
"question":"Which of the following is a common online threat?",
"options":{
"A":"Malicious websites",
"B":"Strong passwords",
"C":"Updated antivirus",
"D":"HTTPS websites"}
},
{
"module_id":4,"difficulty":"easy","correct_option":"A",
"question":"Why is safe browsing important?",
"options":{
"A":"One unsafe click can compromise your system",
"B":"It improves internet speed",
"C":"It encrypts passwords automatically",
"D":"It installs software updates"}
},
{
"module_id":4,"difficulty":"easy","correct_option":"A",
"question":"Which sign indicates an unsafe website?",
"options":{
"A":"No HTTPS",
"B":"Trusted domain",
"C":"Updated SSL certificate",
"D":"Official company logo"}
},
{
"module_id":4,"difficulty":"medium","correct_option":"A",
"question":"Pop-ups asking for personal data are:",
"options":{
"A":"Potential online threats",
"B":"Safe and trustworthy",
"C":"Required for browsing",
"D":"Encrypted automatically"}
},
{
"module_id":4,"difficulty":"medium","correct_option":"A",
"question":"Malvertising refers to:",
"options":{
"A":"Malicious advertisements online",
"B":"Safe online ads",
"C":"Antivirus notifications",
"D":"Encrypted emails"}
},
{
"module_id":4,"difficulty":"medium","correct_option":"A",
"question":"Drive-by downloads are dangerous because:",
"options":{
"A":"They install malware without consent",
"B":"They speed up downloads",
"C":"They protect your system",
"D":"They update browsers"}
},
{
"module_id":4,"difficulty":"easy","correct_option":"A",
"question":"Which is a safe browsing practice?",
"options":{
"A":"Using HTTPS websites",
"B":"Clicking all links freely",
"C":"Disabling antivirus",
"D":"Ignoring software updates"}
},
{
"module_id":4,"difficulty":"medium","correct_option":"A",
"question":"Why should you avoid unknown downloads?",
"options":{
"A":"They may contain malware",
"B":"They improve computer speed",
"C":"They are required for browsers",
"D":"They encrypt files automatically"}
},
{
"module_id":4,"difficulty":"medium","correct_option":"A",
"question":"Which browser feature helps protect against phishing sites?",
"options":{
"A":"Built-in security warnings",
"B":"Faster downloads",
"C":"Tabs management",
"D":"Bookmarking"}
},
{
"module_id":4,"difficulty":"medium","correct_option":"A",
"question":"Excessive ads or redirects on a website may indicate:",
"options":{
"A":"An unsafe website",
"B":"A secure site",
"C":"A fast-loading website",
"D":"An official government website"}
},
{
"module_id":4,"difficulty":"easy","correct_option":"A",
"question":"Using trusted extensions ensures:",
"options":{
"A":"Better online security",
"B":"Faster malware infection",
"C":"Automatic phishing",
"D":"Disabled HTTPS"}
},
{
"module_id":4,"difficulty":"medium","correct_option":"A",
"question":"Keeping browsers updated helps because:",
"options":{
"A":"It patches security vulnerabilities",
"B":"It increases pop-ups",
"C":"It disables antivirus",
"D":"It slows down internet"}
},
{
"module_id":4,"difficulty":"hard","correct_option":"A",
"question":"One careless click can compromise your entire system. This is an example of:",
"options":{
"A":"Unsafe browsing consequences",
"B":"Safe browsing",
"C":"Password security",
"D":"Social engineering defense"}
},

]

for q in quiz_questions:
    c.execute(
        "INSERT INTO questions (module_id, question_text, difficulty, correct_option) VALUES (?, ?, ?, ?)",
        (q["module_id"], q["question"], q["difficulty"], q["correct_option"])
    )
    question_id = c.lastrowid

    for label, text in q["options"].items():
        c.execute(
            "INSERT INTO options (question_id, option_label, option_text) VALUES (?, ?, ?)",
            (question_id, label, text)
        )

conn.commit()
conn.close()

print("ALL quiz questions inserted successfully!")
