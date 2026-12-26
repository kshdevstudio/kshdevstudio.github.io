DEV = "KSH Dev Studio"
EMAIL = "kshdevstudio@gmail.com"
UPDATED = "December 25, 2026"

HOME = f"""
<section class="hero">
  <p class="eyebrow">Independent app developer</p>
  <h1>{DEV}</h1>
  <p class="lead">Small, simple apps that respect your privacy.</p>
</section>
<h2>Apps</h2>
<a class="app-card" href="gatherday/">
  <img src="gatherday/icon.png" alt="" width="64" height="64">
  <span><strong>Gatherday</strong><br>Find a day that works for everyone. Friends answer from a link, no app needed.</span>
</a>
<h2>Contact</h2>
<p>Questions, feedback or privacy requests: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
"""

APP = f"""
<section class="hero app-hero">
  <img src="icon.png" alt="Gatherday app icon" width="96" height="96">
  <div>
    <h1>Gatherday</h1>
    <p class="lead">Find a day that works for everyone.</p>
    <p class="store">Coming soon to Google Play and the App Store.</p>
  </div>
</section>
<h2>How it works</h2>
<ol class="steps">
  <li><strong>Create a meeting.</strong> Pick a date range and the times you could meet.</li>
  <li><strong>Share one link.</strong> Send it in any chat. Friends answer in their browser, with no app or sign-up.</li>
  <li><strong>Paint when you're free.</strong> Everyone brushes over the days and times that work for them.</li>
  <li><strong>Pick the best day.</strong> See who can make it, choose a date and add it to your calendar.</li>
</ol>
<h2>Built for privacy</h2>
<ul>
  <li>Your calendar stays on your phone. Gatherday uses it only to show your conflicts.</li>
  <li>No account, no ads, no tracking.</li>
  <li>Meeting data on our server is deleted automatically 10 days after the meeting.</li>
</ul>
<h2>Works around the world</h2>
<p>Gatherday is available in English and Korean, shows dates in your local format and keeps every meeting in one time zone so nobody gets confused.</p>
<nav class="links">
  <a href="privacy/">Privacy policy</a>
  <a href="support/">Support &amp; FAQ</a>
  <a href="delete-data/">Delete your data</a>
</nav>
"""

PRIVACY = f"""
<h1>Privacy policy</h1>
<p class="meta">Effective {UPDATED}</p>
<p>This policy explains what the Gatherday app for Android and iOS and the Gatherday website (gatherday.onrender.com) do with your information. Gatherday is made by {DEV} ("we").</p>
<div class="summary">
  <h2>In short</h2>
  <ul>
    <li>There is no account or sign-in.</li>
    <li>Your calendar never leaves your phone.</li>
    <li>To coordinate a meeting, our server keeps only the meeting details, nicknames and availability that people choose to share, and deletes them automatically 10 days after the meeting.</li>
    <li>No ads, no analytics, no tracking. We do not sell your data.</li>
  </ul>
</div>

<h2>1. Information kept on your phone</h2>
<ul>
  <li><strong>Calendar events.</strong> If you allow calendar access, Gatherday reads events from the calendars you choose so it can show when you are busy. Copies are stored only inside the app on your phone and are never sent to us.</li>
  <li><strong>Adding to your calendar.</strong> If you turn on “Add to Calendar automatically” in Settings, Gatherday adds the schedules you create in the app and your confirmed meetings to your phone's default calendar. While it is on, changes and deletions you make in the app are applied there too. Delete past events, and any left after you turn it off or uninstall the app, in your calendar. That calendar's account (for example Google or iCloud) may sync them under its own terms.</li>
  <li><strong>Your own entries.</strong> Schedules you type in, meetings you create or answer, and settings such as language and time zone.</li>
</ul>
<p>Calendar access is optional. You can turn it off in your phone's settings. Turning it off does not remove copies already imported; delete them in the app or uninstall the app.</p>

<h2>2. Information sent to our server</h2>
<p>Only when you create or answer a meeting:</p>
<ul>
  <li><strong>From the host:</strong> meeting title and type, date range, time slots, an optional response deadline, the meeting's time zone, and the confirmed date if one is chosen.</li>
  <li><strong>From each guest:</strong> the nickname they type and their availability for each date and time slot.</li>
  <li><strong>Technical data:</strong> random access keys for the invite, host and response links (stored only as one-way hashes), a one-way hash of a random device key used to limit each device to 50 meetings, records used to safely retry a submission, status and timestamps.</li>
</ul>
<p>We never receive your calendar events, their titles, places, notes or exact times. We do not collect names, email addresses, phone numbers, contacts, location or advertising IDs.</p>
<p>Your IP address is used briefly in memory to block excessive requests and is not saved in our database. Our hosting providers may keep standard access logs for a short time.</p>
<p><strong>Who can see it:</strong> anyone with the invite link can see the meeting title, dates and a summary (number of responses, best dates and a calendar of how many people are free, without names). The host can also see each guest's nickname and availability. Please don't put sensitive information in a meeting title or nickname.</p>

<h2>3. Information kept in your browser</h2>
<p>On the website, your browser stores the access keys for meetings you create or answer, your language and time zone settings, and temporary data used to retry a failed submission. Clearing your browser data removes them, along with your ability to edit those meetings or responses.</p>

<h2>4. How we use information</h2>
<p>Only to run meeting coordination: showing invitations, collecting responses, suggesting dates and preventing abuse. We do not use it for advertising, profiling or training AI models, and we do not sell or rent it.</p>
<p><strong>Legal basis (EU/UK):</strong> we process this information to provide the meeting coordination you ask for (contract), and our legitimate interest in keeping the service secure and preventing abuse.</p>

<h2>5. Service providers</h2>
<p>We use these providers to run Gatherday. They process data only on our behalf, under terms that require them to protect it at least as well as this policy describes. We do not use analytics, advertising or other third-party SDKs.</p>
<table>
  <tr><th>Provider</th><th>Purpose</th><th>Location</th></tr>
  <tr><td>Render</td><td>Website and server hosting</td><td>Singapore</td></tr>
  <tr><td>Supabase</td><td>Database</td><td>Singapore</td></tr>
</table>
<p>If you share an invite link in a messaging app, that app handles the message under its own privacy policy. We may disclose information if required by law.</p>

<h2>6. How long we keep it</h2>
<ul>
  <li>Confirmed meetings: deleted 10 days after the meeting ends.</li>
  <li>Unconfirmed meetings: deleted 10 days after the search period ends.</li>
  <li>Cancelled meetings: deleted 10 days after cancellation.</li>
</ul>
<p>Deletion removes the whole meeting: title, dates, nicknames, responses and access keys. Hosts can delete a meeting sooner, and guests can withdraw their response at any time while the meeting is open. See <a href="../delete-data/">Delete your data</a>.</p>

<h2>7. Your rights</h2>
<p>Depending on where you live (for example under the GDPR, UK GDPR, California law or Korea's Personal Information Protection Act), you may ask to access, correct or delete your information, or object to its use. Because there are no accounts, please include the invite link or the meeting title and date and your nickname so we can find it. We reply within 30 days. You may also complain to your local data protection authority.</p>

<h2>8. International transfers</h2>
<p>Our server and database are in Singapore, so your information may be processed outside your country. We use encrypted connections (HTTPS) and keep only the minimum data for a short time.</p>

<h2>9. Security</h2>
<p>All traffic uses HTTPS. Access keys are stored only as hashes, and only the developer can access the server. No method is perfectly secure, but we keep as little data as we can for as short a time as we can.</p>

<h2>10. Children</h2>
<p>Gatherday is not directed at children under 13 (under 14 in Korea), and we do not knowingly collect their information. If you think a child has shared information, contact us and we will delete it.</p>

<h2>11. Changes</h2>
<p>If we change this policy, we will update the date above. For important changes we will also tell you in the app or on this page.</p>

<h2>12. Contact</h2>
<p>{DEV}<br>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
"""

SUPPORT = f"""
<h1>Support</h1>
<p>Email <a href="mailto:{EMAIL}">{EMAIL}</a>. Please tell us your phone model and what you saw on screen. Don't send passwords or your calendar.</p>

<h2>Frequently asked questions</h2>
<details open><summary>Do my friends need to install the app?</summary>
<p>No. Friends open the link in any browser, enter a nickname and paint the times they're free.</p></details>
<details><summary>Can Gatherday see my calendar?</summary>
<p>Gatherday reads your calendar only on your phone to show conflicts. Your events are never uploaded or shared. Friends and the host see only "free" or "not free" for the dates in the meeting.</p></details>
<details><summary>The link takes a while to open.</summary>
<p>The first visit after a quiet period can take up to a minute while the server starts. Please wait and don't tap repeatedly.</p></details>
<details><summary>How do I change or withdraw my response?</summary>
<p>Open the same link on the same phone or browser you used, then choose Edit response or Withdraw response. If you used a different browser or cleared your data, ask the host to remove you.</p></details>
<details><summary>How do I stop taking responses?</summary>
<p>Open the meeting, tap ··· and choose Close responses. The link still opens, but friends see only the summary. You can reopen responses from the same menu.</p></details>
<details><summary>How do I delete a meeting?</summary>
<p>Open the meeting, tap ··· and choose Cancel meeting (Delete meeting once its date has passed). This deletes it from our server for everyone. Meetings are also deleted automatically 10 days after they end.</p></details>
<details><summary>Which time zone is used?</summary>
<p>Each meeting uses the time zone of the person who created it, and that time zone is shown on the invitation.</p></details>
<details><summary>How do I change the language?</summary>
<p>In the app, open Settings and choose Language. Invitations open in the language the host uses.</p></details>
<details><summary>I got a new phone. Where are my meetings?</summary>
<p>Gatherday has no account, so meetings are stored on the phone that created them. Meetings you made on the website can be moved to the app: on the website choose Settings › Connect app, or in the app choose Settings › Import web meeting.</p></details>

<nav class="links">
  <a href="../privacy/">Privacy policy</a>
  <a href="../delete-data/">Delete your data</a>
</nav>
"""

DELETE = f"""
<h1>Delete your Gatherday data</h1>
<p>Gatherday has no accounts. Here is how to delete the information you shared, and what happens automatically.</p>

<h2>Deleted automatically</h2>
<p>Our server deletes every meeting, with its nicknames, responses and access keys, 10 days after the meeting ends (or 10 days after an unconfirmed meeting expires or is cancelled).</p>

<h2>Delete it yourself, right away</h2>
<ul>
  <li><strong>If you created the meeting:</strong> open it in the app or on the website, tap ··· and choose Cancel meeting (Delete meeting once its date has passed).</li>
  <li><strong>If you answered an invitation:</strong> open the same link on the same phone or browser and choose Withdraw response.</li>
  <li><strong>Data on your phone:</strong> delete schedules and meetings in the app, or uninstall the app. Events you imported stay unchanged in your calendar. Events added by “Add to Calendar automatically” are also removed from your calendar when you delete them in the app while it is on, except past events.</li>
  <li><strong>Data in your browser:</strong> clear this site's data in your browser settings.</li>
</ul>

<h2>Ask us to delete it</h2>
<p>Email <a href="mailto:{EMAIL}?subject=Delete%20my%20Gatherday%20data">{EMAIL}</a> with the subject "Delete my data". Include the invite link, or the meeting title and date and your nickname, so we can find it. We delete it within 30 days.</p>

<h2>What is not kept</h2>
<p>After deletion, nothing about the meeting remains in our database. Short-lived logs and backups kept by our hosting providers expire on their regular schedule. Gatherday can't delete messages you sent in other apps, screenshots, or events left in your calendar after you uninstall the app; delete them where they are stored.</p>

<nav class="links">
  <a href="../privacy/">Privacy policy</a>
  <a href="../support/">Support &amp; FAQ</a>
</nav>
"""
