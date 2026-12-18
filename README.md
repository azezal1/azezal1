<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&height=190&color=0:0F0C29,55:302B63,100:24243E&text=Garv%20Kaushik&fontColor=F8FAFC&fontSize=56&fontAlignY=36&desc=azezal1&descAlignY=58&animation=fadeIn" alt="Garv Kaushik" width="100%" />
</p>

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&duration=2400&pause=800&color=F97316&center=true&vCenter=true&width=760&lines=Python+%7C+TypeScript+%7C+Dart+%7C+AI%2FML;Contributing+to+Rocket.Chat%2C+Oppia+and+Django;Computer+vision%2C+RL+and+LLM+pipelines;Full-stack+web+apps+and+Flutter+apps" alt="Python, TypeScript, Dart, AI/ML. Contributing to Rocket.Chat, Oppia and Django." />
</p>

<p align="center">
  <a href="https://github.com/RocketChat/Rocket.Chat/pulls?q=is%3Apr+author%3Aazezal1"><img src="https://img.shields.io/badge/Open%20source-Rocket.Chat-F5455C?style=for-the-badge&labelColor=0F0C29&logo=rocketdotchat&logoColor=white" alt="Rocket.Chat contributor" /></a>
  <a href="https://github.com/oppia/oppia/pulls?q=is%3Apr+author%3Aazezal1"><img src="https://img.shields.io/badge/Open%20source-Oppia-00645C?style=for-the-badge&labelColor=0F0C29" alt="Oppia contributor" /></a>
  <a href="https://github.com/django/django/pulls?q=is%3Apr+author%3Aazezal1"><img src="https://img.shields.io/badge/Open%20source-Django-0C4B33?style=for-the-badge&labelColor=0F0C29&logo=django&logoColor=white" alt="Django contributor" /></a>
  <img src="https://img.shields.io/badge/Based%20in-India-302B63?style=for-the-badge&labelColor=0F0C29" alt="Based in India" />
  <img src="https://img.shields.io/badge/Focus-AI%2FML%20%7C%20Full--stack-F97316?style=for-the-badge&labelColor=0F0C29" alt="Focus: AI/ML and full-stack" />
</p>

<p align="center">
  I build AI/ML pipelines, full-stack web apps and Flutter apps,<br/>
  and I contribute bug fixes to open-source projects, including Rocket.Chat, Oppia and Django.
</p>

<h2 align="center">Open Source</h2>

<p align="center">
  Bug fixes I've sent to production codebases, each with tests.
</p>

<p align="center">
  <a href="https://github.com/search?q=author%3Aazezal1+is%3Apr+-user%3Aazezal1&type=pullrequests">
    <img src="https://img.shields.io/github/issues-search?query=author%3Aazezal1%20is%3Apr%20-user%3Aazezal1&label=Upstream%20PRs&color=F97316&labelColor=0F0C29&style=for-the-badge&logo=github" alt="Pull requests to other projects" />
  </a>
  <a href="https://github.com/search?q=author%3Aazezal1+is%3Apr+is%3Amerged+-user%3Aazezal1&type=pullrequests">
    <img src="https://img.shields.io/github/issues-search?query=author%3Aazezal1%20is%3Apr%20is%3Amerged%20-user%3Aazezal1&label=Merged&color=22C55E&labelColor=0F0C29&style=for-the-badge&logo=git&logoColor=white" alt="Merged pull requests to other projects" />
  </a>
</p>

<table align="center">
  <tr>
    <th align="center" colspan="2">Project</th>
    <th align="center">Fix</th>
    <th align="center" width="140">Status</th>
  </tr>
  <tr>
    <td align="center" width="68" rowspan="3"><a href="https://github.com/RocketChat/Rocket.Chat"><img src="https://github.com/RocketChat.png?size=88" width="44" alt="Rocket.Chat logo" /></a></td>
    <td rowspan="3"><a href="https://github.com/RocketChat/Rocket.Chat"><b>Rocket.Chat</b></a><br/><sub>RocketChat/Rocket.Chat</sub></td>
    <td><b><code>/help</code> ignored the workspace language.</b> It read a setting called <code>language</code>, but the id is <code>Language</code>, so anyone without a personal language got the shortcut list in English. Fixed the id and added tests for the user, workspace, then English fallback.<br/><sub>Reported in <a href="https://github.com/RocketChat/Rocket.Chat/issues/44394">#44394</a></sub></td>
    <td align="center"><a href="https://github.com/RocketChat/Rocket.Chat/pull/44396"><img src="https://img.shields.io/github/pulls/detail/state/RocketChat/Rocket.Chat/44396?label=PR%20%2344396&labelColor=0F0C29&style=flat-square" alt="Pull request 44396 status" /></a></td>
  </tr>
  <tr>
    <td><b><code>IPostUserUpdated</code> asked apps for the wrong method.</b> The Apps Engine interface required <code>executePostUserCreated</code>, but the runtime calls <code>executePostUserUpdated</code>, so apps that followed the type never received user updates. Fixed the type and added type-level tests that fail on the old code.<br/><sub>Reported in <a href="https://github.com/RocketChat/Rocket.Chat/issues/44395">#44395</a></sub></td>
    <td align="center"><a href="https://github.com/RocketChat/Rocket.Chat/pull/44397"><img src="https://img.shields.io/github/pulls/detail/state/RocketChat/Rocket.Chat/44397?label=PR%20%2344397&labelColor=0F0C29&style=flat-square" alt="Pull request 44397 status" /></a></td>
  </tr>
  <tr>
    <td><b>Deletion time limit skipped the read-only room check.</b> With "Block message deleting after (n) minutes" set, <code>canDeleteMessageAsync</code> returned the time check's result early, so users could delete their own messages in read-only rooms. Now the limit only returns early to refuse, and the read-only check still runs. Added a test that failed before the fix.<br/><sub>Reported in <a href="https://github.com/RocketChat/Rocket.Chat/issues/44414">#44414</a></sub></td>
    <td align="center"><a href="https://github.com/RocketChat/Rocket.Chat/pull/44415"><img src="https://img.shields.io/github/pulls/detail/state/RocketChat/Rocket.Chat/44415?label=PR%20%2344415&labelColor=0F0C29&style=flat-square" alt="Pull request 44415 status" /></a></td>
  </tr>
  <tr>
    <td align="center" width="68" rowspan="2"><a href="https://github.com/oppia/oppia"><img src="https://github.com/oppia.png?size=88" width="44" alt="Oppia logo" /></a></td>
    <td rowspan="2"><a href="https://github.com/oppia/oppia"><b>Oppia</b></a><br/><sub>oppia/oppia</sub></td>
    <td><b>Dropdowns in schema-based forms didn't save the selection.</b> The <code>&lt;select&gt;</code> used two-way <code>[(ngModel)]</code> plus <code>(ngModelChange)</code>, so the value changed before <code>updateValue()</code> ran, it saw no change and never notified the form. On the Moderator page, picking "collection" still saved an exploration. Switched to one-way binding and added a DOM-level test.<br/><sub>Fixes <a href="https://github.com/oppia/oppia/issues/22354">#22354</a></sub></td>
    <td align="center"><a href="https://github.com/oppia/oppia/pull/28565"><img src="https://img.shields.io/github/pulls/detail/state/oppia/oppia/28565?label=PR%20%2328565&labelColor=0F0C29&style=flat-square" alt="Pull request 28565 status" /></a></td>
  </tr>
  <tr>
    <td><b>Logged-out tutorial request crashed with a 500.</b> The editor's tutorial-event handler let logged-out users through for published explorations, then asserted a user id. It now requires login and returns a 401 JSON error, with a backend test for the logged-out case.<br/><sub>Fixes <a href="https://github.com/oppia/oppia/issues/19280">#19280</a></sub></td>
    <td align="center"><a href="https://github.com/oppia/oppia/pull/28566"><img src="https://img.shields.io/github/pulls/detail/state/oppia/oppia/28566?label=PR%20%2328566&labelColor=0F0C29&style=flat-square" alt="Pull request 28566 status" /></a></td>
  </tr>
  <tr>
    <td align="center" width="68" rowspan="2"><a href="https://github.com/django/django"><img src="https://github.com/django.png?size=88" width="44" alt="Django logo" /></a></td>
    <td rowspan="2"><a href="https://github.com/django/django"><b>Django</b></a><br/><sub>django/django</sub></td>
    <td><b><code>listurls</code> printed view paths that don't exist.</b> The new command built paths from <code>__module__</code> and <code>__name__</code>, so bound methods, including every admin view, showed up as <code>django.contrib.admin.sites.index</code>. Switched to <code>__qualname__</code>, which gives <code>django.contrib.admin.sites.AdminSite.index</code>. Added tests. Merged into Django's main branch.<br/><sub>Reported in <a href="https://code.djangoproject.com/ticket/37604">ticket #37604</a></sub></td>
    <td align="center"><a href="https://github.com/django/django/pull/22456"><img src="https://img.shields.io/github/pulls/detail/state/django/django/22456?label=PR%20%2322456&labelColor=0F0C29&style=flat-square" alt="Pull request 22456 status" /></a></td>
  </tr>
  <tr>
    <td><b><code>naturaltime</code> crashed on a string or invalid <code>depth</code>.</b> The new <code>depth</code> argument went straight to <code>timesince()</code>, so <code>{{ value|naturaltime:"1" }}</code> or a depth from a context variable raised <code>TypeError</code>, and a depth of 0 crashed the page with <code>ValueError</code>. It now converts the depth with <code>int()</code> and returns the value unchanged when the depth isn't a positive integer, like <code>truncatechars</code>. Added tests.<br/><sub>Reported in <a href="https://code.djangoproject.com/ticket/37630">ticket #37630</a></sub></td>
    <td align="center"><a href="https://github.com/django/django/pull/22493"><img src="https://img.shields.io/github/pulls/detail/state/django/django/22493?label=PR%20%2322493&labelColor=0F0C29&style=flat-square" alt="Pull request 22493 status" /></a></td>
  </tr>
</table>

<h2 align="center">AI / ML Projects</h2>

<table align="center">
  <tr>
    <th align="center" width="170">Project</th>
    <th align="center">What it does</th>
    <th align="center" width="150">Built with</th>
  </tr>
  <tr>
    <td align="center"><a href="https://github.com/azezal1/MotionComic-AI"><b>MotionComic AI</b></a></td>
    <td>Turns manga and comic pages into narrated videos. EasyOCR reads the text, LLaVA describes each panel, Llama writes the narration and Coqui TTS voices it, all on local models.</td>
    <td align="center"><img src="https://skillicons.dev/icons?i=py,fastapi,pytorch,opencv" height="26" alt="Python, FastAPI, PyTorch, OpenCV" /></td>
  </tr>
  <tr>
    <td align="center"><a href="https://github.com/azezal1/MarketSense-RL"><b>MarketSense RL</b></a></td>
    <td>Deep Q-Network agent that learns to trade from historical market data, explains each action with SHAP, and connects to Angel One's broker API.</td>
    <td align="center"><img src="https://skillicons.dev/icons?i=py,pytorch,fastapi,react" height="26" alt="Python, PyTorch, FastAPI, React" /></td>
  </tr>
  <tr>
    <td align="center"><a href="https://github.com/azezal1/Scorelytics"><b>Scorelytics</b></a></td>
    <td>Grades 100-question OMR answer sheets from phone photos for Innomatics Research Labs. OpenCV detects the marks, unclear ones go to an ML fallback, and Celery scores batches in the background.</td>
    <td align="center"><img src="https://skillicons.dev/icons?i=py,fastapi,opencv,postgres,redis" height="26" alt="Python, FastAPI, OpenCV, PostgreSQL, Redis" /></td>
  </tr>
  <tr>
    <td align="center"><a href="https://github.com/azezal1/PatientPulseAI"><b>PatientPulse AI</b></a></td>
    <td>Emergency-room triage assistant: assesses patients in the browser with TensorFlow.js, takes voice commands, and works in English, Hindi, Tamil and Spanish.</td>
    <td align="center"><img src="https://skillicons.dev/icons?i=react,tensorflow,nodejs,express" height="26" alt="React, TensorFlow, Node.js, Express" /></td>
  </tr>
</table>

<h2 align="center">Web, Mobile &amp; Systems</h2>

<table align="center">
  <tr>
    <th align="center" width="170">Project</th>
    <th align="center">What it does</th>
    <th align="center" width="150">Built with</th>
  </tr>
  <tr>
    <td align="center"><a href="https://github.com/azezal1/Vaan-Megam"><b>TDMA Slot Planner</b></a><br/><sub><a href="https://vaan-megam.vercel.app">Live demo ↗</a></sub></td>
    <td>Assigns radio time-slots with distance-2 DSATUR graph colouring, so neighbours and hidden terminals never transmit together. Built for Vaan Megam Networks.</td>
    <td align="center"><img src="https://skillicons.dev/icons?i=py,html" height="26" alt="Python, HTML" /></td>
  </tr>
  <tr>
    <td align="center"><a href="https://github.com/azezal1/Aagman"><b>Aagman</b></a></td>
    <td>Live bus tracking for small cities and rural India: a map-first Flutter app on OpenStreetMap, with Supabase for auth and data.</td>
    <td align="center"><img src="https://skillicons.dev/icons?i=flutter,dart,supabase" height="26" alt="Flutter, Dart, Supabase" /></td>
  </tr>
  <tr>
    <td align="center"><a href="https://github.com/azezal1/GovConnect"><b>GovConnect</b></a></td>
    <td>Citizens report potholes, garbage and broken streetlights with photos and map pins; officials track each complaint from Pending to Resolved.</td>
    <td align="center"><img src="https://skillicons.dev/icons?i=react,tailwind,nodejs,express" height="26" alt="React, Tailwind CSS, Node.js, Express" /></td>
  </tr>
  <tr>
    <td align="center"><a href="https://github.com/azezal1/ArchGreen"><b>ArchGreen</b></a></td>
    <td>Helps architects track green-building certification credits, ranks them by cost and benefit, and gives advice from a Phi-3.5 model running locally.</td>
    <td align="center"><img src="https://skillicons.dev/icons?i=react,tailwind" height="26" alt="React, Tailwind CSS" /></td>
  </tr>
  <tr>
    <td align="center"><a href="https://github.com/azezal1/LeetFlow"><b>LeetFlow</b></a></td>
    <td>Gamified LeetCode tracker with XP, streaks, 75+ badges and per-topic progress.</td>
    <td align="center"><img src="https://skillicons.dev/icons?i=mongodb,express,react,nodejs" height="26" alt="MongoDB, Express, React, Node.js" /></td>
  </tr>
</table>

<h2 align="center">GitHub Activity</h2>

<p align="center">
  <img src="https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=azezal1&theme=tokyonight" alt="Profile details" width="100%" />
</p>

<table align="center">
  <tr>
    <td width="50%">
      <img src="https://github-profile-summary-cards.vercel.app/api/cards/repos-per-language?username=azezal1&theme=tokyonight" alt="Top languages by repository" width="100%" />
    </td>
    <td width="50%">
      <img src="https://github-profile-summary-cards.vercel.app/api/cards/most-commit-language?username=azezal1&theme=tokyonight" alt="Most used language" width="100%" />
    </td>
  </tr>
</table>

<h2 align="center">Stack</h2>

<p align="center">
  <img src="https://skillicons.dev/icons?i=py,ts,js,java,kotlin,dart,react,nextjs,flutter,nodejs,fastapi,postgres,mongodb,supabase,redis,docker,pytorch,tensorflow,opencv,git&perline=10" alt="Python, TypeScript, JavaScript, Java, Kotlin, Dart, React, Next.js, Flutter, Node.js, FastAPI, PostgreSQL, MongoDB, Supabase, Redis, Docker, PyTorch, TensorFlow, OpenCV, Git" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/LLMs-Ollama%20%7C%20LLaVA%20%7C%20Llama-302B63?style=for-the-badge&labelColor=0F0C29" alt="LLMs: Ollama, LLaVA, Llama" />
  <img src="https://img.shields.io/badge/Vision-OpenCV%20%7C%20EasyOCR-F97316?style=for-the-badge&labelColor=0F0C29" alt="Vision: OpenCV, EasyOCR" />
  <img src="https://img.shields.io/badge/RL-DQN%20%7C%20SHAP-302B63?style=for-the-badge&labelColor=0F0C29" alt="RL: DQN, SHAP" />
</p>

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&section=footer&height=120&color=0:24243E,50:302B63,100:0F0C29" alt="" width="100%" />
</p>
