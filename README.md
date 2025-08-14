# Email Validation in Python
<div style="font-family: Arial, sans-serif; line-height: 1.6;">

<h1 style="color:#2C3E50;">📧 Email Validation Script (Using String Function)</h1>

<p>
This Python script validates email addresses <b style="color:#27AE60;">without using regular expressions</b>.  
It checks the format step-by-step and tells the user exactly what’s wrong until they enter a valid email.
</p>

<hr style="border:1px solid #ccc;">

<h2 style="color:#2980B9;">🚀 Features</h2>
<ul>
  <li>No regex — only simple Python string functions</li>
  <li>Detailed error messages</li>
  <li>Loops until a valid email is entered</li>
  <li>Supports common special characters in email</li>
  <li>Beginner-friendly code</li>
</ul>

<h2 style="color:#E67E22;">🛠 Allowed Characters</h2>
<ul>
  <li><b>Local part</b> (before @): Letters, numbers, <code>.</code> <code>_</code> <code>-</code> <code>+</code></li>
  <li><b>Domain part</b> (after @): Letters, numbers, <code>.</code> <code>-</code></li>
</ul>

<hr style="border:1px solid #ccc;">

<h2 style="color:#8E44AD;">📜 How It Works</h2>

<h3 style="color:#27AE60;">1️⃣ Ask the user for an email</h3>
<pre style="background:#F4F6F6; padding:10px; border-radius:5px;"><code class="language-python">email = input("Enter Your Email: ").strip()
</code></pre>
<p><code>input()</code> → gets user input<br>
<code>.strip()</code> → removes spaces at the start &amp; end</p>

<h3 style="color:#27AE60;">2️⃣ Check if it’s at least 6 characters long</h3>
<pre style="background:#F4F6F6; padding:10px; border-radius:5px;"><code class="language-python">if len(email) &lt; 6:
</code></pre>
<p><code>len()</code> counts characters<br>
Must be 6 or more characters</p>

<h3 style="color:#27AE60;">3️⃣ Check if it starts with a letter</h3>
<pre style="background:#F4F6F6; padding:10px; border-radius:5px;"><code class="language-python">if not email[0].isalpha():
</code></pre>
<p><code>.isalpha()</code> → True if only letters<br>
First character must be a letter (A–Z, a–z)</p>

<h3 style="color:#27AE60;">4️⃣ Check for exactly one @</h3>
<pre style="background:#F4F6F6; padding:10px; border-radius:5px;"><code class="language-python">if email.count("@") != 1:
</code></pre>
<p><code>.count("@")</code> counts how many <code>@</code> symbols exist<br>
Must be exactly 1</p>

<h3 style="color:#27AE60;">5️⃣ Split into local and domain parts</h3>
<pre style="background:#F4F6F6; padding:10px; border-radius:5px;"><code class="language-python">local, domain = email.split("@")
</code></pre>
<p>Splits at <code>@</code> into:<br>
<b>Local part</b> → before <code>@</code><br>
<b>Domain part</b> → after <code>@</code></p>

<h3 style="color:#27AE60;">6️⃣ Domain must contain a dot</h3>
<pre style="background:#F4F6F6; padding:10px; border-radius:5px;"><code class="language-python">if "." not in domain:
</code></pre>
<p>Checks if the domain part has at least one <code>.</code> (dot)</p>

<h3 style="color:#27AE60;">7️⃣ Validate the TLD (Top-Level Domain)</h3>
<pre style="background:#F4F6F6; padding:10px; border-radius:5px;"><code class="language-python">tld = domain.split(".")[-1]
if len(tld) &lt; 2 or not tld.isalpha():
</code></pre>
<p>Gets the last part (e.g., <code>com</code> in <code>example.com</code>)<br>
Must have at least 2 letters and only letters</p>

<h3 style="color:#27AE60;">8️⃣ Check allowed characters in local part</h3>
<pre style="background:#F4F6F6; padding:10px; border-radius:5px;"><code class="language-python">all(ch.isalnum() or ch in allowed_specials for ch in local)
</code></pre>
<p><code>.isalnum()</code> → letter or number<br>
<code>ch in allowed_specials</code> → <code>. _ - +</code></p>

<h3 style="color:#27AE60;">9️⃣ Check allowed characters in domain part</h3>
<pre style="background:#F4F6F6; padding:10px; border-radius:5px;"><code class="language-python">all(ch.isalnum() or ch in {".", "-"} for ch in domain)
</code></pre>
<p>Allowed: letters, numbers, dots, hyphens</p>

<h3 style="color:#27AE60;">🔁 Loop Until Valid</h3>
<pre style="background:#F4F6F6; padding:10px; border-radius:5px;"><code class="language-python">while True:
    # all checks...
    if valid:
        break
</code></pre>
<p>Keeps asking until the email is valid</p>

<hr style="border:1px solid #ccc;">

<h2 style="color:#16A085;">🖥 Example Output</h2>

<p><b>Case 1 — Wrong Email</b></p>
<pre style="background:#FDEDEC; padding:10px; border-radius:5px; border:1px solid #E74C3C;"><code>Enter Your Email: johndoe
❌ Wrong Email: Must contain exactly one '@'.
</code></pre>

<p><b>Case 2 — Right Email</b></p>
<pre style="background:#E8F8F5; padding:10px; border-radius:5px; border:1px solid #27AE60;"><code>Enter Your Email: john.doe@example.com
✅ Right Email
</code></pre>

</div>



