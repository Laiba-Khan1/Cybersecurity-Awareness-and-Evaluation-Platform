import sqlite3

conn = sqlite3.connect('database/app.db')
c = conn.cursor()

modules = [

(
"Phishing Awareness",
"""
<h1>MODULE 1: PHISHING AWARENESS</h1>
<h3>Think Before You Click!</h3>

<h2>What is Phishing?</h2>
<p>
Phishing is a type of cyber-attack where attackers impersonate trusted organizations
or individuals to trick users into revealing sensitive information such as:
</p>

<ul>
<li>Login credentials (usernames and passwords)</li>
<li>Credit or debit card details</li>
<li>Bank account information</li>
<li>Personal identity data</li>
</ul>

<p>
Phishing attacks commonly use:
</p>

<ul>
<li>Emails</li>
<li>SMS messages (Smishing)</li>
<li>Phone calls (Vishing)</li>
<li>Fake websites that look completely real</li>
<li>Social media messages</li>
</ul>

<p>
The attacker’s goal is usually financial gain, identity theft, or system compromise.
</p>

<p><strong>Important:</strong>  
Phishing does NOT attack computers first — it attacks human trust.
</p>

<h2>Why Phishing Works So Well</h2>
<p>Attackers exploit human psychology such as:</p>

<ul>
<li>Fear (“Your account will be blocked!”)</li>
<li>Urgency (“Act now!”)</li>
<li>Trust (fake logos and official-looking emails)</li>
<li>Curiosity (“You won a prize!”)</li>
</ul>

<p>
Even educated users can fall victim when rushed or distracted.
</p>

<h2>Common Types of Phishing Attacks</h2>

<h3>Email Phishing</h3>
<p>
Attackers send emails pretending to be banks, universities, or companies
like Google, Microsoft, PayPal, or online shopping platforms.
</p>

<p>These emails often contain:</p>
<ul>
<li>Urgent warnings</li>
<li>Suspicious links</li>
<li>Malicious attachments</li>
</ul>

<p><em>Example:</em>  
“Your account has been compromised. Click here to secure it.”
</p>

<h3>Spear Phishing (Targeted Attacks)</h3>
<p>
This attack targets a specific individual or organization.
The attacker researches the victim beforehand.
</p>

<p><em>Example:</em>  
“Hi Hajra, please review the attached invoice urgently.”
</p>

<h3>Smishing (SMS Phishing)</h3>
<p>
Phishing conducted via text messages, including:
</p>

<ul>
<li>Fake delivery notifications</li>
<li>Fake OTP warnings</li>
<li>Fake bank alerts</li>
<li>Prize or reward messages</li>
</ul>

<h3>Vishing (Voice Phishing)</h3>
<p>
Attackers use phone calls pretending to be:
</p>

<ul>
<li>Bank officials</li>
<li>IT support staff</li>
<li>Law enforcement</li>
</ul>

<h2>Red Flags You MUST Notice</h2>
<ul>
<li>Misspelled email addresses or domains</li>
<li>Generic greetings</li>
<li>Urgent or threatening language</li>
<li>Poor grammar and spelling</li>
<li>Shortened or suspicious URLs</li>
<li>Requests for passwords or OTPs</li>
<li>Attachments from unknown senders</li>
</ul>

<p><strong>Tip:</strong> Always hover over links before clicking.</p>

<h2>How to Stay Safe from Phishing</h2>
<ul>
<li>Verify sender identity</li>
<li>Never share OTPs</li>
<li>Never click suspicious links</li>
<li>Enable Multi-Factor Authentication</li>
<li>Do not download unknown attachments</li>
<li>Report suspicious emails</li>
<li>Use spam filters and antivirus software</li>
</ul>

<h2>Real-World Impact</h2>
<p>
Phishing is responsible for data breaches, financial fraud,
account takeovers, and corporate espionage worldwide.
</p>

<p><strong>Key Takeaway:</strong>  
If something feels urgent or scary — stop and verify first.
</p>
"""
),

(
"Password Security",
"""
<h1>MODULE 2: PASSWORD SECURITY</h1>
<h3>Your Password is Your Digital Lock</h3>

<h2>Why Password Security Matters</h2>
<p>
Passwords are the first line of defense in cybersecurity.
A weak password is like leaving your door unlocked.
</p>

<p>
Weak or reused passwords allow attackers to:
</p>

<ul>
<li>Access personal accounts</li>
<li>Steal sensitive data</li>
<li>Launch further cyber attacks</li>
</ul>

<p><strong>Over 80% of data breaches are linked to weak or reused passwords.</strong></p>

<h2>What Makes a Password Strong?</h2>
<ul>
<li>At least 12–16 characters long</li>
<li>Uppercase and lowercase letters</li>
<li>Numbers and symbols</li>
<li>No dictionary words</li>
<li>No personal information</li>
</ul>

<p>
<strong>Weak:</strong> Laiba123<br>
<strong>Strong:</strong> T!9xR@q7#M$z
</p>

<h2>Common Password Attacks</h2>
<ul>
<li><strong>Brute Force Attack:</strong> tries every combination</li>
<li><strong>Dictionary Attack:</strong> uses common word lists</li>
<li><strong>Credential Stuffing:</strong> reused leaked passwords</li>
</ul>

<h2>Best Password Practices</h2>
<ul>
<li>Use unique passwords for every account</li>
<li>Use password managers</li>
<li>Enable Multi-Factor Authentication</li>
<li>Change passwords after data breaches</li>
</ul>

<h2>Password Managers</h2>
<p>
Password managers generate and store strong passwords securely.
</p>

<ul>
<li>Bitwarden</li>
<li>LastPass</li>
<li>1Password</li>
</ul>

<p><strong>Key Takeaway:</strong>  
One strong password can save you from multiple cyber disasters.
</p>
"""
),

(
"Social Engineering",
"""
<h1>MODULE 3: SOCIAL ENGINEERING</h1>
<h3>The Art of Manipulating Humans</h3>

<h2>What is Social Engineering?</h2>
<p>
Social engineering is the psychological manipulation of people
into revealing confidential information.
</p>

<p><strong>Attackers hack humans, not systems.</strong></p>

<h2>Common Techniques</h2>
<ul>
<li><strong>Pretexting:</strong> Fake identity and story</li>
<li><strong>Baiting:</strong> Free offers containing malware</li>
<li><strong>Tailgating:</strong> Following authorized people</li>
<li><strong>Impersonation:</strong> Pretending to be authority</li>
</ul>

<h2>Psychological Tricks Used</h2>
<ul>
<li>Trust</li>
<li>Fear</li>
<li>Authority</li>
<li>Urgency</li>
<li>Curiosity</li>
</ul>

<h2>Defense Against Social Engineering</h2>
<ul>
<li>Verify identities</li>
<li>Follow security procedures</li>
<li>Do not rush decisions</li>
<li>Attend awareness trainings</li>
<li>Report suspicious behavior</li>
</ul>

<p><strong>Key Takeaway:</strong>  
Technology fails when humans are fooled.
</p>
"""
),

(
"Safe Browsing",
"""
<h1>MODULE 4: SAFE BROWSING</h1>
<h3>Not Every Website is Safe</h3>

<h2>What is Safe Browsing?</h2>
<p>
Safe browsing protects users from malware,
fake websites, scams, and data theft.
</p>

<h2>Common Online Threats</h2>
<ul>
<li>Malicious websites</li>
<li>Fake pop-up warnings</li>
<li>Malvertising</li>
<li>Unsafe browser extensions</li>
<li>Drive-by downloads</li>
</ul>

<h2>Signs of Unsafe Websites</h2>
<ul>
<li>No HTTPS</li>
<li>Too many pop-ups</li>
<li>Fake security warnings</li>
<li>Suspicious URLs</li>
<li>Too-good-to-be-true offers</li>
</ul>

<h2>Safe Browsing Practices</h2>
<ul>
<li>Use HTTPS websites</li>
<li>Keep browsers updated</li>
<li>Avoid unknown downloads</li>
<li>Do not click pop-ups</li>
<li>Use ad blockers</li>
<li>Enable browser security settings</li>
</ul>

<h2>Browser Security Features</h2>
<p>
Modern browsers block phishing sites,
warn about malware, and protect against tracking.
</p>

<p><strong>Key Takeaway:</strong>  
One careless click can compromise your entire system.
</p>
"""
),

# NEW MODULE ADDED HERE
(
"AI and Cybersecurity Awareness",
"""
<h1>MODULE 5: AI AND CYBERSECURITY AWARENESS</h1>
<h3>Be Careful What You Share with AI</h3>

<h2>Why AI Brings New Cybersecurity Risks</h2>
<p>
Artificial Intelligence tools (like ChatGPT, Grok, Gemini, Claude, etc.) are very helpful,
but they also introduce new risks if not used carefully.
</p>

<p>
Attackers are now using AI to make cyberattacks more dangerous and convincing.
At the same time, users can accidentally expose sensitive information when using AI tools.
</p>

<h2>How Attackers Use AI for Cyberattacks</h2>
<ul>
<li><strong>AI-Generated Phishing Emails:</strong> AI can write perfect, personalized phishing emails with no grammar mistakes.</li>
<li><strong>Deepfakes:</strong> AI-created fake videos or voice messages that look and sound real (used in vishing or scams).</li>
<li><strong>AI-Powered Social Engineering:</strong> Attackers use AI to research targets quickly and create highly believable stories.</li>
<li><strong>Fake AI Chatbots:</strong> Malicious websites pretend to offer helpful AI assistants to steal data.</li>
</ul>

<h2>Risks When Using AI Tools</h2>
<ul>
<li><strong>Data Leakage:</strong> Anything you type into public AI tools may be stored and used for training or seen by the company.</li>
<li><strong>Prompt Injection:</strong> Attackers can hide malicious instructions in documents or websites that trick AI into giving harmful advice.</li>
<li><strong>Sensitive Information Exposure:</strong> Never paste passwords, company secrets, customer data, or personal IDs into AI chats.</li>
</ul>

<h2>Safe Practices When Using AI</h2>
<ul>
<li>Never share confidential, personal, or company data with public AI tools.</li>
<li>Use enterprise or private AI versions if available (e.g., company-approved tools).</li>
<li>Be cautious of AI-generated content — verify important information independently.</li>
<li>Don’t blindly trust AI-generated emails, messages, or code.</li>
<li>Avoid clicking links or downloading files suggested by AI unless you trust the source.</li>
<li>Report any suspicious AI behavior or output to your IT/security team.</li>
</ul>

<h2>Red Flags with AI-Related Threats</h2>
<ul>
<li>AI messages that create urgency or fear</li>
<li>Deepfake calls asking for money or information</li>
<li>Unexpected AI-generated content from unknown sources</li>
<li>AI tools asking for login details or payment</li>
</ul>

<p><strong>Key Takeaway:</strong><br>
AI is a powerful tool, but it can be used against you.<br>
Always think before sharing anything with AI — and verify AI-generated content just like any other online information.
</p>
"""
)

]

c.executemany(
    "INSERT INTO modules (title, content) VALUES (?, ?)",
    modules
)

conn.commit()
conn.close()

print("ALL modules (including AI and Cybersecurity Awareness) added successfully!")