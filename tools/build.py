import sys, pathlib
out = pathlib.Path(sys.argv[1])
REL = "https://github.com/Syedhunainshah233/usb-screen-mirror/releases/tag/latest"
APK = "downloads/ScreenLink.apk"
EXE = "downloads/ScreenLink-PC.zip"
EMAIL = "syedhunainshah120@gmail.com"
UPDATED = "December 20, 2026"
ICON_ANDROID = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M17.6 9.48l1.84-3.18a.38.38 0 00-.66-.38l-1.86 3.22A11.4 11.4 0 0012 8.1c-1.75 0-3.38.38-4.92 1.04L5.22 5.92a.38.38 0 00-.66.38L6.4 9.48A10.8 10.8 0 001 18h22a10.8 10.8 0 00-5.4-8.52zM7 15.25a1.25 1.25 0 110-2.5 1.25 1.25 0 010 2.5zm10 0a1.25 1.25 0 110-2.5 1.25 1.25 0 010 2.5z"/></svg>'
ICON_WIN = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M3 5.5l7.5-1v7H3v-6zm0 13l7.5 1v-7H3v6zm8.5 1.1L21 21v-8.5h-9.5v7.1zm0-15.2v7.1H21V3l-9.5 1.4z"/></svg>'
def ic(p): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{p}</svg>'

def page(fname, title, desc, active, body):
    nav = "".join(f'<a href="{h}"{" class=\"active\"" if h==active else ""}>{t}</a>' for h,t in
        [("index.html","Home"),("index.html#features","Features"),("setup-guide.html","Setup Guide"),("index.html#download","Download"),("privacy-policy.html","Privacy Policy"),("terms.html","Terms")])
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="assets/logo.png">
<meta name="theme-color" content="#1a5cff">
<link rel="icon" type="image/png" href="assets/favicon.png">
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
<header class="site"><div class="wrap">
  <a class="brand" href="index.html"><img src="assets/logo.png" alt="ScreenLink logo"><span>Screen<b>Link</b></span></a>
  <nav class="main">{nav}</nav>
</div></header>
{body}
<footer class="site"><div class="wrap">
  <div><strong style="color:#fff">ScreenLink - Mobile and Pc</strong><br>by SyedTechdevelopers<br>Contact: <a href="mailto:{EMAIL}">{EMAIL}</a></div>
  <div class="links"><a href="index.html">Home</a><a href="setup-guide.html">Setup Guide</a><a href="privacy-policy.html">Privacy Policy</a><a href="terms.html">Terms &amp; Conditions</a><a href="{EXE}">Download for PC</a><a href="{APK}">Download for Android</a></div>
  <div class="copy">&copy; 2026 SyedTechdevelopers</div>
</div></footer>
</body>
</html>
'''
    (out/fname).write_text(html)

home = f'''
<section class="hero"><div class="wrap">
  <div>
    <div class="badges"><span class="badge">USB connection</span><span class="badge">Low delay</span><span class="badge">Free</span></div>
    <h1>Play your phone games on your <span>PC</span>.</h1>
    <p class="lead">ScreenLink shows your Android phone's screen on your Windows PC over a USB cable, and lets you control it with your mouse and keyboard. Big screen, smooth gameplay, about 30&ndash;60&nbsp;ms of delay.</p>
    <div class="cta">
      <a class="btn primary" href="{APK}">{ICON_ANDROID} Download for Android</a>
      <a class="btn ghost" href="{EXE}">{ICON_WIN} Download for Windows</a>
    </div>
    <p class="note">New here? Follow the <a href="setup-guide.html">step-by-step setup guide</a>. Needs both apps: the Android app on your phone and the Windows app on your PC.</p>
  </div>
  <div class="art"><img src="assets/logo.png" alt="ScreenLink: phone screen shown on a laptop"></div>
</div></section>

<section id="features"><div class="wrap">
  <h2>Why ScreenLink?</h2>
  <p class="sub">Everything you need to play mobile games on a bigger screen, with real PC controls.</p>
  <div class="grid">
    <div class="card"><div class="ic">{ic('<rect x="2" y="7" width="20" height="10" rx="2"/><path d="M6 12h.01M10 12h4"/>')}</div><h3>USB, not Wi&#8209;Fi</h3><p>A cable connection is steadier and faster than wireless, so the picture doesn't lag or freeze.</p></div>
    <div class="card"><div class="ic">{ic('<path d="M13 2L3 14h9l-1 8 10-12h-9l1-8z"/>')}</div><h3>Very low delay</h3><p>Hardware video encoding and dropped old frames keep the delay around 30&ndash;60&nbsp;ms, so it never builds up.</p></div>
    <div class="card"><div class="ic">{ic('<circle cx="12" cy="12" r="9"/><path d="M12 3v4M12 17v4M3 12h4M17 12h4"/>')}</div><h3>Keyboard &amp; mouse aim</h3><p>Map any on&#8209;screen button to a key, move with W&nbsp;A&nbsp;S&nbsp;D, and aim the camera with your mouse.</p></div>
    <div class="card"><div class="ic">{ic('<path d="M3 12a9 9 0 1018 0 9 9 0 00-18 0"/><path d="M12 7v5l3 3"/>')}</div><h3>Up to 120 fps</h3><p>Matches your phone's real refresh rate: 60, 90 or 120 frames per second where supported.</p></div>
    <div class="card"><div class="ic">{ic('<path d="M4 14v6h16v-6"/><path d="M12 3v12M7 10l5 5 5-5"/>')}</div><h3>File transfer over USB</h3><p>Drag files onto the PC window to send them to your phone, or send files from your phone to your PC with one tap.</p></div>
    <div class="card"><div class="ic">{ic('<rect x="3" y="11" width="18" height="10" rx="2"/><path d="M7 11V7a5 5 0 0110 0v4"/>')}</div><h3>No root needed</h3><p>Control works through USB debugging. Your phone stays as it is: no rooting, no hacks.</p></div>
    <div class="card"><div class="ic">{ic('<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>')}</div><h3>Your screen stays private</h3><p>No account needed. Your screen goes straight from your phone to your PC through the cable and is never uploaded.</p></div>
  </div>
</div></section>

<section class="alt" id="how"><div class="wrap">
  <h2>How it works</h2>
  <p class="sub">Set it up once, then just plug in and play. <a href="setup-guide.html">Full setup guide &rarr;</a> &middot; <a href="setup-guide.html#video">Watch the videos &rarr;</a></p>
  <div class="steps">
    <div class="step"><h3>Turn on USB debugging</h3><p>Settings &rarr; About phone &rarr; tap Build number 7 times. Then Developer options &rarr; USB debugging ON.</p></div>
    <div class="step"><h3>Install the apps</h3><p>Install ScreenLink.apk on your phone and download ScreenLink.exe on your Windows PC.</p></div>
    <div class="step"><h3>Plug in the cable</h3><p>Connect your phone with a USB cable and tap <b>Allow</b> on the USB debugging popup.</p></div>
    <div class="step"><h3>Unlock and play</h3><p>Watch 2 short ads in the app to unlock 10 hours, then open ScreenLink.exe. Press F2 to set up game keys.</p></div>
  </div>
</div></section>

<section id="download"><div class="wrap">
  <div class="download">
    <h2>Download ScreenLink</h2>
    <p>Free for Android phones and Windows PCs (ad&#8209;supported). Always the newest version.</p>
    <div class="cta">
      <a class="btn primary" href="{APK}">{ICON_ANDROID} Android app (.apk)</a>
      <a class="btn ghost" href="{EXE}">{ICON_WIN} Windows app (.exe)</a>
    </div>
    <small>Android app: 6.5 MB (.apk) &middot; Windows app: zip file with ScreenLink.exe inside</small>
  </div>
</div></section>

<section class="alt"><div class="wrap">
  <h2>Questions</h2>
  <p class="sub">Quick answers to common questions.</p>
  <div class="faq">
    <details><summary>Is ScreenLink free?</summary><p>Yes. ScreenLink is free and supported by ads. Watch 2 short ads in the phone app to unlock the PC connection for 10 hours. Watch more ads any time to add more time.</p></details>
    <details><summary>Does it work over Wi&#8209;Fi?</summary><p>No. ScreenLink uses a USB cable on purpose, because it gives a lower and steadier delay than wireless.</p></details>
    <details><summary>Do I need to root my phone?</summary><p>No. Only USB debugging needs to be turned on in Developer options.</p></details>
    <details><summary>Which PCs are supported?</summary><p>Windows PCs. On first run the PC app downloads Google's Android platform tools (adb) automatically if they are missing.</p></details>
    <details><summary>Is my screen uploaded anywhere?</summary><p>No. The video only travels through the USB cable from your phone to your PC. Read our <a href="privacy-policy.html">Privacy Policy</a>.</p></details>
    <details><summary>Can I send files between my PC and phone?</summary><p>Yes. Drag files onto the PC window to send them to your phone, or use <b>Send files to PC</b> in the app (or Share &rarr; Send to PC) to send files to your PC. Everything goes through the USB cable. See the <a href="setup-guide.html#files">setup guide</a>.</p></details>
    <details><summary>Which games can I play?</summary><p>Any game on your phone. You choose which keyboard keys press which on&#8209;screen buttons, and the setup is saved separately for landscape and portrait.</p></details>
  </div>
</div></section>
'''
page("index.html","ScreenLink - Mobile and Pc | Play phone games on your PC",
     "ScreenLink mirrors your Android phone screen to your Windows PC over USB with low delay, and lets you control games with keyboard and mouse.",
     "index.html", home)

privacy = f'''
<div class="legal-hero"><div class="wrap"><h1>Privacy Policy</h1><p>ScreenLink - Mobile and Pc &middot; Effective date: {UPDATED}</p></div></div>
<div class="wrap"><article class="legal">
<div class="summary"><strong>In short:</strong> We (SyedTechdevelopers) do not collect or store your personal data, and your screen is sent only through the USB cable to your own PC. The Android app shows ads from Google AdMob, and Google may collect some device data (such as your advertising ID) to show and measure ads, as explained below.</div>

<h2>1. Who we are</h2>
<p>This Privacy Policy explains how the ScreenLink - Mobile and Pc Android app (package name <code>com.syedtechdevelopers.screenlinkpc</code>) and its companion Windows app (together, the &ldquo;App&rdquo;) handle information. The App is developed by SyedTechdevelopers (&ldquo;we&rdquo;, &ldquo;us&rdquo;).</p>

<h2>2. Information we collect</h2>
<p>We do not collect any personal information ourselves. The App has no sign&#8209;up or login, and we do not run servers that receive data from the App. The only third&#8209;party services in the App are Google AdMob and its mediation partners (including Unity Ads), described in section 3.</p>

<h2>3. Advertising (Google AdMob and Unity Ads)</h2>
<p>The Android app is free and shows ads (banner ads, app open ads and rewarded ads) provided by Google AdMob and its mediation partners, including Unity Ads. When ads are loaded or shown, Google and Unity may collect and use information such as:</p>
<ul>
<li>your device's advertising ID (Android Advertising ID);</li>
<li>device and app information (device model, operating system version, language, app version);</li>
<li>IP address and approximate location derived from it;</li>
<li>ad interaction data (which ads were shown, clicked or completed).</li>
</ul>
<p>They use this information to show ads, measure them, prevent fraud and, where you allow it, personalise ads. If you are in the European Economic Area, the UK or Switzerland, the App shows Google's consent message before personalised ads are used, and you can change your choice later. You can also reset or delete your advertising ID, or opt out of ads personalisation, in your phone's <b>Settings &rarr; Google &rarr; Ads</b> (or <b>Settings &rarr; Privacy &rarr; Ads</b>).</p>
<p>Learn more: <a href="https://policies.google.com/technologies/ads" rel="noopener">How Google uses data for advertising</a>, <a href="https://policies.google.com/technologies/partner-sites" rel="noopener">How Google uses information from apps that use its services</a>, and the <a href="https://unity.com/legal/game-player-and-app-user-privacy-policy" rel="noopener">Unity Ads privacy policy</a>.</p>

<h2>4. Screen capture</h2>
<p>The App's purpose is to show your phone's screen on your PC. To do this it captures your screen (using Android's screen capture feature, which asks for your permission, or through USB debugging that you turn on yourself). The captured video:</p>
<ul>
<li>is encoded on your phone and sent only to your own PC through the USB cable;</li>
<li>is shown live on your PC and is not recorded or saved by the App;</li>
<li>is never uploaded to the internet or sent to us or to any third party.</li>
</ul>
<p>While screen capture is active, anything visible on your phone (including notifications) is visible on your PC. You can stop it at any time from the App, from the notification, or by unplugging the cable.</p>

<h2>5. Control of your phone</h2>
<p>When you use your PC's keyboard and mouse to control your phone, these inputs are sent from your PC to your phone through the USB cable only. They are not stored or sent anywhere else.</p>

<h2>6. Android permissions</h2>
<ul>
<li><strong>Internet and network state:</strong> used to load ads from Google AdMob and Unity Ads, and by Android for the local connection between the phone app and the PC app. The screen stream only uses your phone's local address (127.0.0.1), reached through the USB cable, and is never sent over the internet.</li>
<li><strong>Advertising ID (AD_ID):</strong> used by Google AdMob and Unity Ads to show and measure ads, as described in section 3.</li>
<li><strong>Foreground service / media projection:</strong> to keep screen sharing running and show a notification while it is active.</li>
<li><strong>Notifications:</strong> to show that screen sharing is on.</li>
<li><strong>Wake lock:</strong> to keep the stream running while you play.</li>
</ul>

<h2>7. Data stored on your devices</h2>
<p>The Android app saves your unlock time (how long the PC connection stays unlocked) and your quality choice on your phone only. The Windows app saves your settings (quality, frame rate) and your key mappings in a file on your own PC (in <code>%LOCALAPPDATA%\\ScreenLink</code>). This data stays on your PC and you can delete it at any time. On first run, if the Android platform tools (adb) are missing, the Windows app downloads them directly from Google's official server; that download is governed by Google's own terms and privacy policy.</p>

<h2>8. Sharing of information</h2>
<p>We do not sell, trade or share any personal information. Information collected by Google AdMob and Unity Ads is handled by them under their own privacy policies.</p>

<h2>9. Children's privacy</h2>
<p>The App is not directed at children under 13, and we do not knowingly collect personal information from children. If you believe a child has provided personal information through the App, contact us and we will help remove it.</p>

<h2>10. Security</h2>
<p>Because the stream and controls travel only over a direct USB connection to your own computer, they are not exposed to the internet. Only connect your phone to computers you trust, and allow USB debugging only for your own PC.</p>

<h2>11. Changes to this policy</h2>
<p>We may update this Privacy Policy from time to time. Any changes will be posted on this page with a new &ldquo;Last updated&rdquo; date.</p>

<h2>12. Contact us</h2>
<p>If you have any questions about this Privacy Policy, contact SyedTechdevelopers at <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</article></div>
'''
page("privacy-policy.html","Privacy Policy | ScreenLink - Mobile and Pc",
     "Privacy Policy for the ScreenLink - Mobile and Pc app by SyedTechdevelopers.","privacy-policy.html",privacy)

terms = f'''
<div class="legal-hero"><div class="wrap"><h1>Terms &amp; Conditions</h1><p>ScreenLink - Mobile and Pc &middot; Effective date: {UPDATED}</p></div></div>
<div class="wrap"><article class="legal">
<p>These Terms &amp; Conditions (&ldquo;Terms&rdquo;) apply to the ScreenLink - Mobile and Pc Android app and its companion Windows app (together, the &ldquo;App&rdquo;), developed by SyedTechdevelopers (&ldquo;we&rdquo;, &ldquo;us&rdquo;). By downloading or using the App, you agree to these Terms. If you do not agree, please do not use the App.</p>

<h2>1. What the App does</h2>
<p>The App shows your Android phone's screen on your Windows PC over a USB cable and lets you control your phone using your PC's keyboard and mouse.</p>

<h2>2. Ads and unlocking</h2>
<p>The App is free and supported by ads from Google AdMob and its mediation partners, including Unity Ads. To use the PC connection, you watch 2 short rewarded ads in the Android app, which unlocks the connection for 10 hours. You can watch more ads to add more time. Ad availability depends on Google, and we may change the number of ads, the unlock time or how ads are shown at any time. You must not use tools or tricks to skip, block or fake ads or the unlock.</p>

<h2>3. Licence to use</h2>
<p>We give you a free, personal, non&#8209;exclusive and non&#8209;transferable licence to use the App on devices you own or are allowed to use. You may not sell, rent or redistribute the App as your own, or use the App's name or logo without our permission.</p>

<h2>4. Your responsibilities</h2>
<ul>
<li>You must turn on USB debugging yourself. Only allow USB debugging for computers you own and trust.</li>
<li>You are responsible for what is shown on your screen while it is shared, including private messages and notifications.</li>
<li>You must not use the App for anything illegal, or to access or control a device without its owner's permission.</li>
</ul>

<h2>5. Games and third&#8209;party apps</h2>
<p>Some games and apps have their own rules about using a keyboard, mouse or other input tools. It is your responsibility to follow the terms of any game or app you use with ScreenLink. We are not responsible for any warning, suspension or ban applied by a game or app developer.</p>

<h2>6. Third&#8209;party tools</h2>
<p>The Windows app uses Google's Android platform tools (adb), which it may download from Google on first run. Those tools are provided under Google's own terms.</p>

<h2>7. Updates</h2>
<p>We may update, change or stop offering the App or any of its features at any time, without notice.</p>

<h2>8. No warranty</h2>
<p>The App is provided &ldquo;as is&rdquo; and &ldquo;as available&rdquo;, without warranties of any kind. We do not promise that the App will work on every phone or PC, be free of errors, or have a specific delay or frame rate.</p>

<h2>9. Limitation of liability</h2>
<p>To the fullest extent permitted by law, SyedTechdevelopers is not liable for any loss of data, damage to devices, lost game progress, account bans or any other direct or indirect damage that comes from using or not being able to use the App.</p>

<h2>10. Privacy</h2>
<p>Your use of the App is also covered by our <a href="privacy-policy.html">Privacy Policy</a>, which also explains how Google AdMob and Unity Ads use data to show ads.</p>

<h2>11. Changes to these Terms</h2>
<p>We may update these Terms from time to time. Changes will be posted on this page with a new &ldquo;Last updated&rdquo; date. Using the App after changes means you accept the new Terms.</p>

<h2>12. Contact us</h2>
<p>If you have any questions about these Terms, contact SyedTechdevelopers at <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</article></div>
'''
page("terms.html","Terms & Conditions | ScreenLink - Mobile and Pc",
     "Terms & Conditions for the ScreenLink - Mobile and Pc app by SyedTechdevelopers.","terms.html",terms)

VIDEOS = [("Mobile setup", "eU_AvkgZgaU"), ("PC setup", "2QI_f3PmCSA")]
video = '<div class="videos">' + "".join(
    f'<div><h3>{name}</h3><div class="video"><iframe src="https://www.youtube-nocookie.com/embed/{vid}" title="ScreenLink {name.lower()} video" loading="lazy" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div>'
    f'<p><a href="https://youtu.be/{vid}" rel="noopener">Watch on YouTube</a></p></div>' for name, vid in VIDEOS) + '</div>'

guide = f'''
<div class="legal-hero"><div class="wrap"><h1>Setup Guide</h1><p>Download and set up ScreenLink on your phone and PC, step by step. Takes about 5 minutes, only once.</p></div></div>
<div class="wrap guide">

<div class="toc card">
  <strong>On this page</strong>
  <a href="#video">1. Video guides</a>
  <a href="#need">2. What you need</a>
  <a href="#mobile">3. Mobile setup</a>
  <a href="#pc">4. PC setup</a>
  <a href="#connect">5. Connect and play</a>
  <a href="#keys">6. Set up game controls</a>
  <a href="#files">7. Send files</a>
  <a href="#problems">8. Problems?</a>
</div>

<h2 id="video">1. Video guides</h2>
{video}

<h2 id="need">2. What you need</h2>
<div class="grid">
  <div class="card"><div class="ic">{ic('<rect x="7" y="2" width="10" height="20" rx="2"/><path d="M11 18h2"/>')}</div><h3>Android phone</h3><p>Android 7.0 or newer.</p></div>
  <div class="card"><div class="ic">{ic('<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M2 20h20"/>')}</div><h3>Windows PC</h3><p>Windows 10 or 11 laptop or desktop.</p></div>
  <div class="card"><div class="ic">{ic('<path d="M12 2v14M8 6l4-4 4 4M7 16h10v4H7z"/>')}</div><h3>USB data cable</h3><p>A cable that can transfer data (not a charge&#8209;only cable).</p></div>
</div>

<h2 id="mobile">3. Mobile setup</h2>
<h3>Step 1: Download and install the Android app</h3>
<ol>
  <li>On your phone, tap <a class="btn primary small" href="{APK}">{ICON_ANDROID} Download ScreenLink.apk</a></li>
  <li>When the download finishes, open <b>ScreenLink.apk</b> from your notifications or the <b>Downloads</b> folder.</li>
  <li>If Android says <i>&ldquo;For your security, your phone is not allowed to install unknown apps&rdquo;</i>, tap <b>Settings</b>, turn on <b>Allow from this source</b>, then go back.</li>
  <li>Tap <b>Install</b>, then <b>Done</b>.</li>
</ol>
<h3>Step 2: Turn on Developer options</h3>
<ol>
  <li>Open <b>Settings &rarr; About phone</b>.</li>
  <li>Find <b>Build number</b> and tap it <b>7 times</b>. (On Xiaomi/Redmi/POCO it is <b>MIUI version</b> or <b>OS version</b>; on Samsung it is under <b>Software information</b>.)</li>
  <li>Enter your PIN if asked. You will see <i>&ldquo;You are now a developer!&rdquo;</i></li>
</ol>
<h3>Step 3: Turn on USB debugging</h3>
<ol>
  <li>Go to <b>Settings &rarr; System &rarr; Developer options</b> (on some phones it is directly in Settings or under <b>Additional settings</b>).</li>
  <li>Turn on <b>USB debugging</b> and tap <b>OK</b>.</li>
  <li><b>Xiaomi / Redmi / POCO only:</b> also turn on <b>USB debugging (Security settings)</b>, otherwise mouse and keyboard control will not work.</li>
</ol>

<h2 id="pc">4. PC setup</h2>
<h3>Step 1: Download the Windows app</h3>
<ol>
  <li>On your PC, click <a class="btn primary small" href="{EXE}">{ICON_WIN} Download for Windows (.zip)</a></li>
  <li>Right&#8209;click <b>ScreenLink-PC.zip</b> and choose <b>Extract All</b>. Put the folder anywhere, for example your Desktop. Nothing needs to be installed.</li>
  <li>If Chrome says <i>&ldquo;Suspicious download blocked&rdquo;</i>, open the downloads list, click the <b>&rsaquo;</b> arrow next to the file and choose <b>Download suspicious file</b> (or <b>Keep</b>). This happens with new apps that are not widely downloaded yet.</li>
</ol>
<h3>Step 2: First run</h3>
<ol>
  <li>Double&#8209;click <b>ScreenLink.exe</b>.</li>
  <li>If Windows shows <i>&ldquo;Windows protected your PC&rdquo;</i>, click <b>More info</b> and then <b>Run anyway</b>. This appears because the app is new, not because it is unsafe.</li>
  <li>On the very first run, the app downloads Google's Android platform tools (adb) automatically if your PC doesn't have them. Keep the internet on for this first time only.</li>
</ol>

<h2 id="connect">5. Connect and play</h2>
<ol>
  <li>Connect your phone to the PC with the USB cable.</li>
  <li>On the phone, a popup <i>&ldquo;Allow USB debugging?&rdquo;</i> appears. Tick <b>Always allow from this computer</b> and tap <b>Allow</b>.</li>
  <li>Open the <b>ScreenLink</b> app on your phone. Under <b>PC connection</b>, tap <b>Watch ad</b> and watch 2 short ads. It will show <b>Unlocked</b> for 10 hours. (Watch more ads later to add more time.)</li>
  <li>Open <b>ScreenLink.exe</b> on the PC. Your phone screen appears in the window within a few seconds. Nothing else to tap on the phone.</li>
  <li>Press <b>F11</b> for full screen and <b>Esc</b> to leave full screen.</li>
</ol>
<div class="tip"><strong>If the screen doesn't appear:</strong> open the ScreenLink app on your phone, pick a quality (Fast, HD or Full) and tap <b>Start</b>, then allow the screen capture permission. The PC app will connect automatically.</div>
<p>To pause mirroring, tap <b>Stop</b> in the phone app. Tap <b>Start</b> to continue.</p>
<p><b>Next time</b> you only need to plug in the cable and open ScreenLink.exe. When your 10 hours are over, watch 2 more ads to unlock again.</p>

<h2 id="keys">6. Set up game controls</h2>
<p><b>Basic mouse:</b> left click / drag = touch and swipe, right click = Back, middle click = Home.</p>
<ol>
  <li>Open your game on the phone, then press <b>F2</b> in the PC window to enter setup mode.</li>
  <li>Click any on&#8209;screen button, then press a keyboard key (for example <b>Space</b>, <b>R</b>, <b>1</b>). That key now presses that button.</li>
  <li>Click the <b>fire</b> button and press <b>F5</b> to put it on the left mouse button. Click the <b>scope</b> button and press <b>F6</b> to put it on the right mouse button.</li>
  <li>Click the middle of the <b>joystick</b> and press <b>F3</b> to move with <b>W A S D</b>. Use <b>+</b> / <b>&minus;</b> to change the joystick size.</li>
  <li>Click an empty area used to turn the camera and press <b>F4</b> for mouse aim.</li>
  <li>Right&#8209;click a key to delete it. Use <b>[</b> / <b>]</b> to change aim speed.</li>
  <li>Press <b>F2</b> again to save. Landscape and portrait setups are saved separately.</li>
</ol>
<p><b>While playing:</b> press <b>Ctrl</b> to turn mouse aim on or off. With aim on, the mouse is hidden, moving it turns the camera, and left/right click fire and scope.</p>

<h2 id="files">7. Send files between PC and phone</h2>
<p>While your phone is connected with the USB cable, you can move files both ways. No internet needed.</p>
<h3>PC &rarr; phone</h3>
<ol>
  <li>Drag any file (photo, video, APK, document) from your PC and drop it onto the ScreenLink window.</li>
  <li>The file is saved on your phone in <b>Download/ScreenLink</b>.</li>
</ol>
<h3>Phone &rarr; PC</h3>
<ol>
  <li>In the ScreenLink app, tap <b>Send files to PC</b> and pick your files. Or in any app (Gallery, Files&hellip;) tap <b>Share &rarr; Send to PC</b>.</li>
  <li>The files appear on your PC in <b>Downloads&#92;ScreenLink</b>. Press <b>F8</b> in the ScreenLink window to open that folder.</li>
</ol>

<h2 id="problems">8. Problems?</h2>
<div class="faq">
  <details><summary>The app says &ldquo;Locked&rdquo;</summary><p>Tap <b>Watch ad</b> and watch 2 ads to the end. Keep the internet on so ads can load. If no ad is available, the app unlocks anyway.</p></details>
  <details><summary>PC says no device found</summary><p>Check that USB debugging is ON, try another cable or USB port, and make sure you tapped <b>Allow</b> on the phone popup. Unlock your phone and reconnect the cable to see the popup again.</p></details>
  <details><summary>Screen shows but mouse/keyboard does nothing</summary><p>On Xiaomi, Redmi and POCO phones, turn on <b>USB debugging (Security settings)</b> in Developer options, then reconnect.</p></details>
  <details><summary>The picture lags</summary><p>Choose <b>Fast</b> quality in the phone app, use a USB 3 port and a good cable, and close other heavy apps on the PC.</p></details>
  <details><summary>Chrome or Windows blocked the download</summary><p>In Chrome, open Downloads, click the <b>&rsaquo;</b> arrow and choose <b>Download suspicious file</b> / <b>Keep</b>. If Windows shows a blue warning, click <b>More info &rarr; Run anyway</b>. If your antivirus removed it, <a href="{EXE}">download it again</a> and allow it.</p></details>
  <details><summary>The &ldquo;Allow USB debugging?&rdquo; popup never appears</summary><p>In Developer options, tap <b>Revoke USB debugging authorizations</b>, then unplug and plug the cable in again with the phone unlocked. Set the USB mode to <b>File transfer</b> if asked.</p></details>
</div>
<p style="margin-top:24px">Still stuck? Email us at <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</div>
'''
page("setup-guide.html","Setup Guide | ScreenLink - Mobile and Pc",
     "Step-by-step guide to download and set up ScreenLink on your Android phone and Windows PC.","setup-guide.html",guide)
