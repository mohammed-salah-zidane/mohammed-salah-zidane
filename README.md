<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./.github/assets/banner-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="./.github/assets/banner-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./.github/assets/banner-dark.svg">
  <img width="100%" src="./.github/assets/banner-light.svg" alt="Mohamed Salah. Senior iOS Engineer, Mobile Tech Lead. Cairo to remote. 8+ years shipping iOS, BuildingLink (NYC, remote), solo founder of Pockito, 10+ engineers mentored.">
</picture>
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/mohamed-salah-zidane/"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-mohamed--salah--zidane-0F7B69?style=flat-square&labelColor=24292F&logo=linkedin&logoColor=white"></a>
  <a href="mailto:mohamed.zidane95@gmail.com"><img alt="Email" src="https://img.shields.io/badge/Email-mohamed.zidane95%40gmail.com-0F7B69?style=flat-square&labelColor=24292F&logo=gmail&logoColor=white"></a>
  <a href="https://apps.apple.com/us/app/pockito-ai-expense-tracker/id6755700782"><img alt="Pockito on the App Store" src="https://img.shields.io/badge/App%20Store-Pockito-0F7B69?style=flat-square&labelColor=24292F&logo=appstore&logoColor=white"></a>
  <a href="https://play.google.com/store/apps/details?id=com.pockito"><img alt="Pockito on Google Play" src="https://img.shields.io/badge/Google%20Play-Pockito-0F7B69?style=flat-square&labelColor=24292F&logo=googleplay&logoColor=white"></a>
  <img alt="Location" src="https://img.shields.io/badge/Cairo-Egypt-0F7B69?style=flat-square&labelColor=24292F&logo=googlemaps&logoColor=white">
  <img alt="Years" src="https://img.shields.io/badge/iOS-8%2B%20years-0F7B69?style=flat-square&labelColor=24292F&logo=swift&logoColor=white">
  <img alt="Profile views" src="https://komarev.com/ghpvc/?username=mohammed-salah-zidane&style=flat-square&color=0F7B69&labelColor=24292F&label=profile+views">
</p>

> **Senior iOS Engineer and Mobile Tech Lead.** Eight years shipping production iOS apps in Swift, SwiftUI, UIKit and Objective-C, from consumer apps at scale ([TheCryptoApp](https://apps.apple.com/us/app/the-crypto-app-news-alerts/id1339112917), 4M+ downloads) to enterprise fleets ([BuildingLink](https://www.buildinglink.com), 80+ white-label iOS flavors automated through Fastlane and the App Store Connect API). Raised App Store ratings from **1.2 to 4.7** and cut startup time by **40%** with Instruments. Solo founder of [**Pockito**](https://pockitoai.app), an AI-powered expense tracker for iPhone and Android (4.7★ on the App Store, 24 languages).

## Currently

```text
  ▸ Senior iOS Engineer @ BuildingLink     NYC, remote               Apr 2025 to now
  ▸ Solo founder & iOS Engineer @ Pockito  App Store, Google Play    Jan 2026 to now
  ▸ Mentoring 10+ engineers across iOS & Flutter
  ▸ Building with AI every day, and author of the Claude Code harness kit
  ▸ Open to staff and lead iOS roles, remote-first
```

**Day job:** re-architecting the BuildingLink Resident and GEO Staff iOS apps, from UIKit to Swift and SwiftUI, and running the CI/CD pipeline that signs, builds and ships **80+ white-label iOS flavors** in under 24 hours.

**Nights and weekends:** Pockito. I designed it, built it, branded it, localized it into 24 languages, and shipped it solo on the App Store. Then I brought it to Android.

**AI, day by day:** it has become my superpower, and the more I understand how it works, the more I get from it. I build with Claude Code every day, keep up with the tools as they change, and turned the way I work into an open-source plugin, the [**Claude Code harness kit**](https://github.com/mohammed-salah-zidane/claude-code-harness-kit).

## Pockito, my AI expense tracker

<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./.github/assets/pockito-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="./.github/assets/pockito-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./.github/assets/pockito-dark.svg">
  <img width="100%" src="./.github/assets/pockito-light.svg" alt="Pockito, the AI expense tracker that acts, not just answers. Its features circle the wallet on three rings: Apple Pay, bank texts, voice and receipts; then the assistant, subscriptions, repeating and net worth; then zakat, gold prices, entries by hand and import. 24 languages, 17 widgets, 1,000+ banks. On iPhone, Android and the Mac.">
</picture>
</p>

**The AI expense tracker that *acts*, not just answers.** Bank SMS, Apple Pay, voice, receipts, manual entry and import: six ways to capture what you spend, on autopilot. Solo-built from idea to App Store in Swift 6 and SwiftUI.

`Swift 6 strict concurrency` `SwiftUI` `@Observable` `WidgetKit` `App Intents` `Swift Charts` `Core Data` `StoreKit 2` `Vision` `Speech` `CryptoKit` `OpenAI` `Kotlin` `Jetpack Compose`

[**App Store**](https://apps.apple.com/us/app/pockito-ai-expense-tracker/id6755700782) &nbsp;|&nbsp; [**Google Play**](https://play.google.com/store/apps/details?id=com.pockito) &nbsp;|&nbsp; [**pockitoai.app**](https://pockitoai.app)

<details>
<summary><b>What's inside</b></summary>

- **Architecture.** Modular Swift packages: `Domain`, `Data`, the features and the design system. MVVM with SwiftUI and the Observation framework, NavigationStack routing, the repository pattern, dependency injection, and async/await throughout.
- **AI chatbot.** A natural-language interface on the OpenAI API with function calling and structured outputs. It creates budgets, logs bills and answers spending questions, with full **Egyptian Arabic dialect** support.
- **Capture.** On-device receipt OCR (Vision), voice tracking (Speech), a bank-SMS parser with 54 banks and wallets built in and AI for the rest, and Apple Pay capture through Shortcuts and App Intents. **1,000+ banks** and 200+ wallets to pick from, across 104 countries.
- **Beyond expenses.** Bills, subscriptions and expected income in one Repeating tab, your net worth, a zakat calculator and gold prices.
- **System integrations.** **17 widgets** for the Home Screen, 6 for the Lock Screen and 3 Control Center buttons, with interactive controls and *"Hey Siri, log expense"*. Spending is drawn with Swift Charts.
- **Privacy first.** Sign in to keep your devices in sync, or use Incognito Mode with no account and your data stored on the phone, with CryptoKit encryption and biometric authentication. Backups go to your own iCloud Drive or Google Drive. No bank login. No data sharing.
- **Localization.** String Catalogs (`.xcstrings`) in 24 languages, with right-to-left support.
- **Two platforms.** The Android app is written in Kotlin and Jetpack Compose and is kept in step with the iPhone app.
- **CI/CD.** Fastlane and GitHub Actions. Metadata and screenshots are automated through the App Store Connect API.

</details>

## Claude Code harness kit, my open-source plugin

<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./.github/assets/kit-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="./.github/assets/kit-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./.github/assets/kit-dark.svg">
  <img width="100%" src="./.github/assets/kit-light.svg" alt="Claude Code harness kit. From a ticket to a reviewed, tested pull request in seven stages: the ticket is checked, the design is read and not guessed, everything is built with its tests, one review, one test run, a hand test on a device, and a pull request that is ready to merge.">
</picture>
</p>

**The way I work with Claude Code, as a plugin anyone can install.** It takes a ticket or a design to a reviewed, tested pull request. Several sessions share one machine through one queue for builds and tests, and guards refuse the commands that lose work, such as a forced push. I build Pockito with it.

```text
/plugin marketplace add mohammed-salah-zidane/claude-code-harness-kit
/plugin install kit@harness-kit
```

[**See the kit**](https://github.com/mohammed-salah-zidane/claude-code-harness-kit) &nbsp;|&nbsp; [**Every step in words**](https://github.com/mohammed-salah-zidane/claude-code-harness-kit/blob/main/docs/flow.md) &nbsp;|&nbsp; <img alt="Stars" src="https://img.shields.io/github/stars/mohammed-salah-zidane/claude-code-harness-kit?style=flat-square&label=stars&color=0F7B69&labelColor=24292F">

## Impact at scale

<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./.github/assets/numbers-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="./.github/assets/numbers-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./.github/assets/numbers-dark.svg">
  <img width="100%" src="./.github/assets/numbers-light.svg" alt="4M+ TheCryptoApp downloads: TrustSwap, iOS Tech Lead. App Store rating lift from 1.2 to 4.7: BuildingLink Resident and GEO. 80+ iOS flavors automated: BuildingLink, Fastlane and the App Store Connect API. 24 languages shipped: Pockito, String Catalogs. 40% faster startup time: driven by Instruments.">
</picture>
</p>

## Domain expertise

The areas where I have shipped real production iOS. I personally architected and shipped each of these end to end.

<table>
<tr>
<td width="50%" valign="top">

<picture><source media="(prefers-color-scheme: dark)" srcset="./.github/assets/icon-ai-dark.svg"><img src="./.github/assets/icon-ai-light.svg" width="40" height="40" alt=""></picture>

#### AI and machine learning on mobile

On-device Vision for receipt OCR, Speech for voice tracking, Foundation Models, Apple Intelligence, Core ML, the OpenAI API with function calling and structured outputs, and the Claude API.

**Shipped:** the Pockito AI chatbot, which speaks the Egyptian Arabic dialect; Mentor AI at Quiet; a bank-SMS parser with 54 banks and wallets built in and AI for the rest.

</td>
<td width="50%" valign="top">

<picture><source media="(prefers-color-scheme: dark)" srcset="./.github/assets/icon-payments-dark.svg"><img src="./.github/assets/icon-payments-light.svg" width="40" height="40" alt=""></picture>

#### Payments and monetization

StoreKit 2, in-app purchases through RevenueCat, Adapty and Apphud, Apple Pay, Google Pay, Stripe, Adyen, PayTabs and the Paymob SDK.

**Shipped:** the PayTabs iOS SDK, as its author; TheCryptoApp Pro subscriptions; Pockito Free and Pro; the Ionic Native plugin on npm.

</td>
</tr>
<tr>
<td width="50%" valign="top">

<picture><source media="(prefers-color-scheme: dark)" srcset="./.github/assets/icon-access-dark.svg"><img src="./.github/assets/icon-access-light.svg" width="40" height="40" alt=""></picture>

#### IoT and access control

The Brivo, Salto, ButterflyMX and Latch smart-lock SDKs, CoreBluetooth (BLE), and vendor REST and OAuth.

**Shipped:** BuildingLink Resident, with door unlock, visitor entry, amenity booking and package alerts across 6,500+ buildings.

</td>
<td width="50%" valign="top">

<picture><source media="(prefers-color-scheme: dark)" srcset="./.github/assets/icon-realtime-dark.svg"><img src="./.github/assets/icon-realtime-light.svg" width="40" height="40" alt=""></picture>

#### Real-time and WebSockets

REST, GraphQL, WebSocket, Socket.IO, OAuth 2.0, RSA and biometric authentication.

**Shipped:** TheCryptoApp, live crypto price monitoring across 4M+ installs; the SayTV Chat SDK, built into partner streaming apps.

</td>
</tr>
<tr>
<td width="50%" valign="top">

<picture><source media="(prefers-color-scheme: dark)" srcset="./.github/assets/icon-languages-dark.svg"><img src="./.github/assets/icon-languages-light.svg" width="40" height="40" alt=""></picture>

#### Localization at scale

String Catalogs (<code>.xcstrings</code>), NSLocalizedString, easy_localization, right-to-left and left-to-right layouts, and 24-language pipelines.

**Shipped:** Pockito in 24 languages, with the Egyptian Arabic dialect for its AI; BuildingLink in several regions; MyHome.ie.

</td>
<td width="50%" valign="top">

<picture><source media="(prefers-color-scheme: dark)" srcset="./.github/assets/icon-speed-dark.svg"><img src="./.github/assets/icon-speed-light.svg" width="40" height="40" alt=""></picture>

#### Performance and profiling

Instruments (Time Profiler, Allocations, Leaks), LLDB, caching strategies and memory tuning.

**Shipped:** a 40% shorter startup at BuildingLink; smoother scrolling in MyHome.ie; Freejna stabilized for 500K users; an App Store rating raised from 1.2 to 4.7.

</td>
</tr>
</table>

## Career

<table>
  <tr><td width="160" valign="top"><sub><b>Apr 2025 to now</b></sub></td><td valign="top"><a href="https://www.buildinglink.com"><b>BuildingLink</b></a>, Senior iOS Engineer. NYC, remote.<br><sub>Resident and GEO Staff on iOS, 80+ white-label flavors, 6,500+ buildings.</sub></td></tr>
  <tr><td width="160" valign="top"><sub><b>Apr 2023 to Apr 2025</b></sub></td><td valign="top"><b>Square1</b>, Staff Mobile Software Engineer. Dublin, remote.<br><sub>The Business Post, Riide (40+ flavors), MyHome.ie, Coosto and the SayTV Chat SDK.</sub></td></tr>
  <tr><td width="160" valign="top"><sub><b>Apr 2022 to Apr 2023</b></sub></td><td valign="top"><b>Quiet</b>, Senior Mobile Software Engineer. Paris, remote.<br><sub>Clean Manager, TikDown, Habits with Henry, Puff Count, Mentor AI and QuietOpsToolkit.</sub></td></tr>
  <tr><td width="160" valign="top"><sub><b>Apr 2020 to Apr 2022</b></sub></td><td valign="top"><b>TrustSwap</b>, iOS Tech Lead. Canada, remote.<br><sub><a href="https://apps.apple.com/us/app/the-crypto-app-news-alerts/id1339112917">TheCryptoApp</a>, 4M+ downloads. Built the iOS team from scratch and led the move to Clean Architecture.</sub></td></tr>
  <tr><td width="160" valign="top"><sub><b>Oct 2019 to Apr 2020</b></sub></td><td valign="top"><b>PayTabs</b>, Senior iOS SDK Engineer. Cairo, remote.<br><sub>The iOS SDK and its cross-platform wrappers for Flutter, React Native, Cordova and Ionic.</sub></td></tr>
  <tr><td width="160" valign="top"><sub><b>Oct 2018 to Oct 2019</b></sub></td><td valign="top"><b>Roaa Technology</b>, Mobile Engineer. Dubai, remote.<br><sub>Freejna, 500K users. Crash-rate stabilization and a performance refactor.</sub></td></tr>
  <tr><td width="160" valign="top"><sub><b>Jan 2018 to Oct 2018</b></sub></td><td valign="top"><b>Alamat Tech</b>, iOS Engineer. Cairo.<br><sub>Ride-hailing: Aladarby (User and Captain), Rakeb and Rakeb Captain.</sub></td></tr>
</table>

## Mentorship and leadership

<table>
<tr>
<td width="50%" valign="top">

#### People

- **Built the iOS team from scratch at TrustSwap** (2020). Hired engineers, set the hiring bar, ran technical interviews.
- **Mentored 10+ engineers** across iOS (Swift, SwiftUI, Clean Architecture, async/await) and Flutter (Bloc, Riverpod).
- **Supported stricter code review** at BuildingLink and Square1.
- **Coached engineers through real architecture migrations:** UIKit to SwiftUI, legacy to Clean.

</td>
<td width="50%" valign="top">

#### Process

- **Set up Scrum, a Git branching strategy and a code-review process** at TrustSwap that raised quality and release predictability.
- **Defined mobile development standards, code review and architectural patterns** across iOS and Flutter at Quiet.
- **Owned mobile architecture** across distributed teams at Square1.
- **Ran system design reviews** and drove the adoption of engineering standards.

</td>
</tr>
</table>

## Toolbox

<p align="center">
  <a href="https://skillicons.dev"><img src="https://skillicons.dev/icons?i=swift,apple,flutter,dart,kotlin,firebase,figma,git,github,githubactions,vscode,bash&perline=12" alt="Swift, Apple, Flutter, Dart, Kotlin, Firebase, Figma, Git, GitHub, GitHub Actions, VS Code and Bash"></a>
</p>

#### Core iOS

<p>
  <img src="https://img.shields.io/badge/Swift_6-24292F?style=flat-square&logo=swift&logoColor=36CAB3" alt="Swift">
  <img src="https://img.shields.io/badge/Objective--C-24292F?style=flat-square&logo=apple&logoColor=36CAB3" alt="Objective-C">
  <img src="https://img.shields.io/badge/SwiftUI-24292F?style=flat-square&logo=swift&logoColor=36CAB3" alt="SwiftUI">
  <img src="https://img.shields.io/badge/UIKit-24292F?style=flat-square&logo=apple&logoColor=36CAB3" alt="UIKit">
  <img src="https://img.shields.io/badge/Xcode-24292F?style=flat-square&logo=xcode&logoColor=36CAB3" alt="Xcode">
</p>

<table>
  <tr><td width="150" valign="top"><b>Languages</b></td><td>Swift 6, Objective-C, C/C++</td></tr>
  <tr><td width="150" valign="top"><b>UI frameworks</b></td><td>SwiftUI, UIKit, WidgetKit, App Intents, App Shortcuts, Live Activities (ActivityKit), Swift Charts, Swift Macros, Observation (<code>@Observable</code>), NavigationStack, Combine</td></tr>
  <tr><td width="150" valign="top"><b>Apple frameworks</b></td><td>HealthKit, Core ML, Vision, Speech, Foundation Models, StoreKit 2, CryptoKit, LocalAuthentication, CloudKit, Core Bluetooth</td></tr>
  <tr><td width="150" valign="top"><b>Concurrency</b></td><td>Swift 6 strict, async/await, Actors, MainActor, GlobalActor, Structured Concurrency, Sendable, Task Groups, AsyncSequence, GCD</td></tr>
  <tr><td width="150" valign="top"><b>Architecture</b></td><td>Clean Modular, MVVM, MV (SwiftUI), TCA, VIPER, Coordinator, Repository, SOLID, Protocol-Oriented, Dependency Injection</td></tr>
  <tr><td width="150" valign="top"><b>Data and storage</b></td><td>Core Data, SwiftData, Realm, Keychain, iCloud Drive</td></tr>
  <tr><td width="150" valign="top"><b>Testing</b></td><td>Swift Testing (Xcode 16), XCTest, XCUITest, TDD, Mocking</td></tr>
</table>

#### Cross-platform (Flutter)

<p>
  <img src="https://img.shields.io/badge/Flutter-24292F?style=flat-square&logo=flutter&logoColor=36CAB3" alt="Flutter">
  <img src="https://img.shields.io/badge/Dart-24292F?style=flat-square&logo=dart&logoColor=36CAB3" alt="Dart">
  <img src="https://img.shields.io/badge/Bloc-24292F?style=flat-square&logo=flutter&logoColor=36CAB3" alt="Bloc">
  <img src="https://img.shields.io/badge/Riverpod-24292F?style=flat-square&logo=flutter&logoColor=36CAB3" alt="Riverpod">
</p>

<details>
<summary>The whole Flutter toolbox</summary>

<table>
  <tr><td width="150" valign="top"><b>Language</b></td><td>Dart 3 (sound null safety)</td></tr>
  <tr><td width="150" valign="top"><b>Framework</b></td><td>Flutter 3.x, Material 3, Cupertino, custom widgets and theming</td></tr>
  <tr><td width="150" valign="top"><b>State</b></td><td>Bloc, Cubit, Riverpod, Provider, GetX</td></tr>
  <tr><td width="150" valign="top"><b>Architecture</b></td><td>Clean, MVVM, feature-first modules, get_it, injectable</td></tr>
  <tr><td width="150" valign="top"><b>Networking</b></td><td>Dio, Retrofit, freezed, json_serializable, build_runner</td></tr>
  <tr><td width="150" valign="top"><b>Storage</b></td><td>Hive, Isar, sqflite, secure_storage</td></tr>
  <tr><td width="150" valign="top"><b>Routing and tests</b></td><td>GoRouter, AutoRoute, Navigator 2.0, flutter_test, mocktail, golden</td></tr>
  <tr><td width="150" valign="top"><b>Native bridge</b></td><td>Platform Channels, Method Channels, Pigeon, FFI, Swift and Kotlin plugins</td></tr>
</table>

</details>

#### Delivery and practice

<p>
  <img src="https://img.shields.io/badge/Fastlane-24292F?style=flat-square&logo=fastlane&logoColor=36CAB3" alt="Fastlane">
  <img src="https://img.shields.io/badge/GitHub_Actions-24292F?style=flat-square&logo=githubactions&logoColor=36CAB3" alt="GitHub Actions">
  <img src="https://img.shields.io/badge/Xcode_Cloud-24292F?style=flat-square&logo=xcode&logoColor=36CAB3" alt="Xcode Cloud">
  <img src="https://img.shields.io/badge/Bitrise-24292F?style=flat-square&logo=bitrise&logoColor=36CAB3" alt="Bitrise">
  <img src="https://img.shields.io/badge/Firebase-24292F?style=flat-square&logo=firebase&logoColor=36CAB3" alt="Firebase">
  <img src="https://img.shields.io/badge/Figma-24292F?style=flat-square&logo=figma&logoColor=36CAB3" alt="Figma">
</p>

<details>
<summary>CI/CD, payments, AI and the rest</summary>

<table>
  <tr><td width="150" valign="top"><b>CI/CD</b></td><td>Fastlane, fastlane match, Xcode Cloud, GitHub Actions, GitLab CI/CD, Bitrise, Codemagic, App Store Connect API, TestFlight</td></tr>
  <tr><td width="150" valign="top"><b>Profiling</b></td><td>Instruments (Time Profiler, Allocations, Leaks), LLDB</td></tr>
  <tr><td width="150" valign="top"><b>Networking</b></td><td>REST, GraphQL, WebSocket, Socket.IO, OAuth 2.0, RSA, biometric</td></tr>
  <tr><td width="150" valign="top"><b>AI and ML on device</b></td><td>Foundation Models, Apple Intelligence, Core ML, Vision, Speech, OpenAI API (function calling and structured outputs), Claude API</td></tr>
  <tr><td width="150" valign="top"><b>Payments</b></td><td>StoreKit 2, IAP (RevenueCat, Adapty, Apphud), Apple Pay, Google Pay, Stripe, Adyen, PayTabs, Paymob</td></tr>
  <tr><td width="150" valign="top"><b>IoT and access</b></td><td>Brivo, Salto, ButterflyMX, Latch, CoreBluetooth (BLE)</td></tr>
  <tr><td width="150" valign="top"><b>Localization</b></td><td>String Catalogs (.xcstrings), NSLocalizedString, easy_localization, 24-language deployment, RTL/LTR</td></tr>
  <tr><td width="150" valign="top"><b>Observability</b></td><td>Firebase Analytics, Crashlytics, Amplitude, Mixpanel, New Relic</td></tr>
  <tr><td width="150" valign="top"><b>AI dev tooling</b></td><td>Claude Code, Cursor, GitHub Copilot, Codex (spec-driven agentic flows)</td></tr>
</table>

</details>

## Selected work

<table>
<tr>
<td width="50%" valign="top">

<h3><a href="https://github.com/mohammed-salah-zidane/claude-code-harness-kit">Claude Code harness kit</a> &nbsp;<img alt="Stars" src="https://img.shields.io/github/stars/mohammed-salah-zidane/claude-code-harness-kit?style=flat-square&label=stars&color=0F7B69&labelColor=24292F"></h3>
<p><sub>Python, Claude Code plugin, open source</sub></p>
<p>Takes a ticket or a design to a reviewed, tested pull request, and lets several sessions share one machine.</p>

</td>
<td width="50%" valign="top">

<h3><a href="https://apps.apple.com/us/app/pockito-ai-expense-tracker/id6755700782">Pockito</a> &nbsp;<sub>Private repository</sub></h3>
<p><sub>iOS and Android, Swift 6, SwiftUI, modular SPM, OpenAI, StoreKit 2, 24 languages</sub></p>
<p>The AI expense tracker on the App Store and Google Play. Built alone end to end: architecture, design system, brand, store optimization and infrastructure.</p>

</td>
</tr>
<tr>
<td width="50%" valign="top">

<h3>Frame &nbsp;<sub>Private repository</sub></h3>
<p><sub>iOS 17+, Swift 6 strict, SwiftUI, Clean Architecture, MVVM and Coordinator</sub></p>
<p>An offline-first photography app in the style of Unsplash with a full monetization funnel: paywall, win-back, restore and sponsored insertion. <b>363 tests across three tiers.</b></p>

</td>
<td width="50%" valign="top">

<h3><a href="https://github.com/mohammed-salah-zidane/SwiftyNet">SwiftyNet</a> &nbsp;<img alt="Stars" src="https://img.shields.io/github/stars/mohammed-salah-zidane/SwiftyNet?style=flat-square&label=stars&color=0F7B69&labelColor=24292F"></h3>
<p><sub>Swift, networking library, open source</sub></p>
<p>A generic, lightweight Swift network layer with simple HTTP requests and response handling.</p>

</td>
</tr>
<tr>
<td width="50%" valign="top">

<h3><a href="https://github.com/mohammed-salah-zidane/TwitterClone">TwitterClone</a> &nbsp;<img alt="Stars" src="https://img.shields.io/github/stars/mohammed-salah-zidane/TwitterClone?style=flat-square&label=stars&color=0F7B69&labelColor=24292F"></h3>
<p><sub>Swift, MVVM, RxSwift, SOLID</sub></p>
<p>A modular reference iOS app that shows architecture components built for scale, testing and maintenance.</p>

</td>
<td width="50%" valign="top">

<h3><a href="https://github.com/mohammed-salah-zidane/SwiftHeadFirstDesignPatterns">SwiftHeadFirstDesignPatterns</a> &nbsp;<img alt="Stars" src="https://img.shields.io/github/stars/mohammed-salah-zidane/SwiftHeadFirstDesignPatterns?style=flat-square&label=stars&color=0F7B69&labelColor=24292F"></h3>
<p><sub>Swift, educational, design patterns</sub></p>
<p>The classic <em>Head First Design Patterns</em> examples, written again in idiomatic Swift.</p>

</td>
</tr>
<tr>
<td width="50%" valign="top">

<h3><a href="https://github.com/mohammed-salah-zidane/network-framework-with-requests-recording">Network Recording Framework</a> &nbsp;<img alt="Stars" src="https://img.shields.io/github/stars/mohammed-salah-zidane/network-framework-with-requests-recording?style=flat-square&label=stars&color=0F7B69&labelColor=24292F"></h3>
<p><sub>Swift, developer tool</sub></p>
<p>A Swift networking framework that records every request, to help you trace what an API does in flight.</p>

</td>
<td width="50%" valign="top">

<h3><a href="https://github.com/mohammed-salah-zidane/iOSCareerPath">iOSCareerPath</a> &nbsp;<img alt="Stars" src="https://img.shields.io/github/stars/mohammed-salah-zidane/iOSCareerPath?style=flat-square&label=stars&color=0F7B69&labelColor=24292F"></h3>
<p><sub>Career guide, leadership</sub></p>
<p>A practitioner's map of the iOS career path: what to learn, in what order, at each level.</p>

</td>
</tr>
<tr>
<td width="50%" valign="top">

<h3><a href="https://github.com/mohammed-salah-zidane/GithubClient">GithubClient</a> &nbsp;<img alt="Stars" src="https://img.shields.io/github/stars/mohammed-salah-zidane/GithubClient?style=flat-square&label=stars&color=0F7B69&labelColor=24292F"></h3>
<p><sub>Swift, modular MVVM, RxSwift, SwiftyNet</sub></p>
<p>A GitHub client for iOS on the same modular architecture I use in production work, built on SwiftyNet.</p>

</td>
<td width="50%" valign="top">

<h3>And more</h3>
<p>60 public repositories and counting, on <a href="https://github.com/mohammed-salah-zidane?tab=repositories">my repositories page</a>.</p>

</td>
</tr>
</table>

## Open source and SDKs

- [**Claude Code harness kit**](https://github.com/mohammed-salah-zidane/claude-code-harness-kit): a plugin with the working order, the guards and the shared queue. MIT licence.
- [**SwiftyNet**](https://github.com/mohammed-salah-zidane/SwiftyNet): a Swift networking library, used across personal and educational projects.
- [**PayTabs Ionic Native plugin**](https://www.npmjs.com/package/paytabs-ionic-native): the cross-platform Ionic wrapper I authored around the native PayTabs iOS and Android SDKs. Published to npm.
- [**Network-Framework-With-Requests-Recording**](https://github.com/mohammed-salah-zidane/network-framework-with-requests-recording): captures and replays requests, for debugging mobile API traffic.

## Production apps

25+ apps shipped across 9 years, newest first. Live App Store links where the app is still available.

<table>
  <tr>
    <td valign="top" width="200"><b>My own product</b><br><sub>2026 to now<br>Solo founder</sub></td>
    <td valign="top">
      <img src="https://is1-ssl.mzstatic.com/image/thumb/Purple221/v4/00/4b/17/004b173d-5e33-47fd-2cb5-0d39cfc020c7/AppIcon-0-0-1x_U007epad-0-1-0-sRGB-85-220.png/96x96bb.jpg" width="28" height="28" align="center" alt="">&nbsp; <a href="https://apps.apple.com/us/app/pockito-ai-expense-tracker/id6755700782"><b>Pockito, AI Expense Tracker</b></a><br>Built end to end, alone. Swift 6, SwiftUI, <code>@Observable</code>. 24 languages, 4.7★. Also on <a href="https://play.google.com/store/apps/details?id=com.pockito">Google Play</a>.
    </td>
  </tr>
  <tr>
    <td valign="top" width="200"><b>BuildingLink</b><br><sub>2025 to now<br>Senior iOS Engineer<br>NYC, remote</sub></td>
    <td valign="top">
      <img src="https://is1-ssl.mzstatic.com/image/thumb/Purple221/v4/5f/8d/36/5f8d3672-23a6-4ff4-0b07-85522f2e9356/ResidentAppIcon-0-0-1x_U007emarketing-0-11-0-85-220.png/96x96bb.jpg" width="28" height="28" align="center" alt="">&nbsp; <a href="https://apps.apple.com/us/app/buildinglink-resident-app/id355921355"><b>BuildingLink Resident</b></a><br>Property communication, package alerts, work orders and visitor entry. 6,500+ buildings.<br><br>
      <img src="https://is1-ssl.mzstatic.com/image/thumb/Purple221/v4/fa/b3/f6/fab3f694-0a3b-4a08-66a4-dc13262e7773/AppIcon-0-0-1x_U007emarketing-0-0-0-7-0-0-P3-85-220.png/96x96bb.jpg" width="28" height="28" align="center" alt="">&nbsp; <a href="https://apps.apple.com/us/app/geo-staff-app-by-buildinglink/id465966658"><b>GEO Staff</b></a><br>The front-desk and engineering workflow for property staff.<br><br>
      <img src="./.github/assets/app-flavors.svg" width="28" height="28" align="center" alt="">&nbsp; <b>80+ white-label flavors</b><br>Of Resident. Signing, branding and App Store Connect delivery are fully automated, in less than 24 hours.
    </td>
  </tr>
  <tr>
    <td valign="top" width="200"><b>Square1</b><br><sub>2023 to 2025<br>Staff Mobile Engineer<br>Dublin, remote</sub></td>
    <td valign="top">
      <img src="https://is1-ssl.mzstatic.com/image/thumb/Purple211/v4/3a/51/d6/3a51d6be-a962-c4e7-6098-56ba41bb58b9/AppIcon-businesspost-0-0-1x_U007epad-0-1-85-220.png/96x96bb.jpg" width="28" height="28" align="center" alt="">&nbsp; <a href="https://apps.apple.com/us/app/the-business-post/id467117236"><b>The Business Post</b></a><br>Ireland's business daily, on iOS.<br><br>
      <img src="https://is1-ssl.mzstatic.com/image/thumb/Purple211/v4/dc/56/0c/dc560c47-8479-4844-487e-0aa1a43b9cde/AppIcon-0-0-1x_U007epad-0-1-85-220.png/96x96bb.jpg" width="28" height="28" align="center" alt="">&nbsp; <a href="https://apps.apple.com/us/app/myhome-ie/id368923847"><b>MyHome.ie</b></a><br>Ireland's largest property portal, tuned with Instruments.<br><br>
      <img src="https://is1-ssl.mzstatic.com/image/thumb/Purple211/v4/2d/f7/75/2df77518-3a08-e0a2-bc19-ade8c4132aca/AppIcon-0-0-1x_U007epad-0-1-0-85-220.png/96x96bb.jpg" width="28" height="28" align="center" alt="">&nbsp; <a href="https://apps.apple.com/us/app/coosto/id778600146"><b>Coosto</b></a><br>A social-media management platform.<br><br>
      <img src="https://is1-ssl.mzstatic.com/image/thumb/Purple211/v4/bf/6c/61/bf6c6120-baec-a732-d76a-1ec4d1f5236c/AppIcon-0-0-1x_U007emarketing-0-8-0-85-220.png/96x96bb.jpg" width="28" height="28" align="center" alt="">&nbsp; <a href="https://apps.apple.com/us/app/riide/id1131008247"><b>Riide</b></a><br>Private-hire fleets, in <b>40+ white-label flavors</b>.<br><br>
      <img src="./.github/assets/app-saytv.svg" width="28" height="28" align="center" alt="">&nbsp; <b>SayTV Chat SDK</b><br>Chat built into partner streaming apps.
    </td>
  </tr>
  <tr>
    <td valign="top" width="200"><b>Quiet</b><br><sub>2022 to 2023<br>Senior Mobile Engineer<br>Paris, remote</sub></td>
    <td valign="top">
      <img src="https://is1-ssl.mzstatic.com/image/thumb/Purple221/v4/4f/fb/6a/4ffb6ac8-61cd-9ec3-3387-e81ffb34cf78/AppIcon-0-0-1x_U007epad-0-1-0-0-85-220.png/96x96bb.jpg" width="28" height="28" align="center" alt="">&nbsp; <a href="https://apps.apple.com/us/app/clean-manager-storage-cleaner/id1579881271"><b>Clean Manager</b></a><br>Storage cleanup and duplicate photo detection.<br><br>
      <img src="./.github/assets/app-mentor-ai.svg" width="28" height="28" align="center" alt="">&nbsp; <b>Mentor AI</b><br>A daily coach powered by OpenAI. No longer on the App Store.<br><br>
      <img src="https://is1-ssl.mzstatic.com/image/thumb/Purple221/v4/fd/55/f1/fd55f1a0-5e7c-7c6d-2810-7b5773301b8b/AppIcon-0-0-1x_U007epad-0-0-sRGB-85-220.png/96x96bb.jpg" width="28" height="28" align="center" alt="">&nbsp; <a href="https://apps.apple.com/us/app/habits-with-henry/id1530541067"><b>Habits with Henry</b></a><br>A habit tracker for adults with ADHD.<br><br>
      <img src="https://is1-ssl.mzstatic.com/image/thumb/Purple221/v4/fe/90/2e/fe902e93-ab40-5112-865d-4815536eab72/AppIcon-0-0-1x_U007epad-0-1-85-220.png/96x96bb.jpg" width="28" height="28" align="center" alt="">&nbsp; <a href="https://apps.apple.com/us/app/puff-count-quit-vaping-now/id1488580640"><b>Puff Count</b></a><br>A companion for quitting vaping.<br><br>
      <img src="./.github/assets/app-tikdown.svg" width="28" height="28" align="center" alt="">&nbsp; <b>TikDown</b><br>A TikTok video saver, now retired.<br><br>
      <img src="./.github/assets/app-quietops.svg" width="28" height="28" align="center" alt="">&nbsp; <b>QuietOpsToolkit</b><br>The internal SDK for subscriptions, analytics, push and flags across Quiet's apps.
    </td>
  </tr>
  <tr>
    <td valign="top" width="200"><b>TrustSwap</b><br><sub>2020 to 2022<br>iOS Tech Lead<br>Canada, remote</sub></td>
    <td valign="top">
      <img src="https://is1-ssl.mzstatic.com/image/thumb/Purple221/v4/77/d1/c9/77d1c943-cbb2-6013-a3ca-2b221e9abd0b/AppIcon-0-1x_U007emarketing-0-0-0-8-0-0-0-85-220-0.png/96x96bb.jpg" width="28" height="28" align="center" alt="">&nbsp; <a href="https://apps.apple.com/us/app/the-crypto-app-news-alerts/id1339112917"><b>TheCryptoApp</b></a><br>Crypto portfolio and real-time alerts. <b>4M+ downloads.</b> Built the iOS team from scratch, led the Clean Architecture migration, and added Pro subscriptions, OAuth 2.0 and RSA encryption.
    </td>
  </tr>
  <tr>
    <td valign="top" width="200"><b>PayTabs</b><br><sub>2019 to 2020<br>Senior SDK Engineer<br>Cairo, remote</sub></td>
    <td valign="top">
      <img src="./.github/assets/app-paytabs-sdk.svg" width="28" height="28" align="center" alt="">&nbsp; <b>PayTabs iOS SDK</b><br>The production payments SDK, shipped to integration partners.<br><br>
      <img src="./.github/assets/app-paytabs-ionic.svg" width="28" height="28" align="center" alt="">&nbsp; <a href="https://www.npmjs.com/package/paytabs-ionic-native"><b>PayTabs Ionic Native plugin</b></a><br>Written from scratch and published to npm.<br><br>
      <img src="./.github/assets/app-wrappers.svg" width="28" height="28" align="center" alt="">&nbsp; <b>Cross-platform wrappers</b><br>Flutter, React Native and Cordova, all on top of the native iOS and Android SDKs.
    </td>
  </tr>
  <tr>
    <td valign="top" width="200"><b>Roaa Technology</b><br><sub>2018 to 2019<br>Mobile Engineer<br>Dubai, remote</sub></td>
    <td valign="top">
      <img src="https://is1-ssl.mzstatic.com/image/thumb/Purple221/v4/02/06/57/0206572c-f009-34cc-3647-9aa45db8ed5b/AppIcon-0-0-1x_U007emarketing-0-6-0-85-220.png/96x96bb.jpg" width="28" height="28" align="center" alt="">&nbsp; <a href="https://apps.apple.com/us/app/freejna/id1493282650"><b>Freejna</b></a><br>UAE classifieds and marketplace. <b>500K users.</b> Stabilization, a performance refactor and Android parity.
    </td>
  </tr>
  <tr>
    <td valign="top" width="200"><b>Alamat Tech</b><br><sub>2018<br>iOS Engineer<br>Cairo</sub></td>
    <td valign="top">
      <img src="https://is1-ssl.mzstatic.com/image/thumb/Purple211/v4/97/ed/b5/97edb5e8-00f3-5917-a49e-2dba02ae5251/AppIcon-0-0-1x_U007emarketing-0-7-0-85-220.png/96x96bb.jpg" width="28" height="28" align="center" alt="">&nbsp; <a href="https://apps.apple.com/us/app/%D8%B9%D9%84%D9%89-%D8%AF%D8%B1%D8%A8%D9%8A/id1509395264"><b>Aladarby, Rider</b></a><br>Ride-hailing, the passenger's half of a two-app suite.<br><br>
      <img src="https://is1-ssl.mzstatic.com/image/thumb/Purple112/v4/0b/e4/76/0be47679-4271-44bc-2263-ba4330d82a2e/AppIcon-0-0-1x_U007emarketing-0-7-0-85-220.png/96x96bb.jpg" width="28" height="28" align="center" alt="">&nbsp; <a href="https://apps.apple.com/us/app/%D8%B9%D9%84%D9%89-%D8%AF%D8%B1%D8%A8%D9%8A-%D9%83%D8%A7%D8%A8%D8%AA%D9%86/id1509095481"><b>Aladarby, Captain</b></a><br>The driver's half.<br><br>
      <img src="https://is1-ssl.mzstatic.com/image/thumb/Purple125/v4/a2/da/ef/a2daefba-da97-e2be-5721-774a9f2e2144/AppIcon-1x_U007emarketing-0-7-0-0-85-220-0.png/96x96bb.jpg" width="28" height="28" align="center" alt="">&nbsp; <a href="https://apps.apple.com/us/app/rakeb-captain/id1541858039"><b>Rakeb Captain</b></a><br>The driver companion to the Rakeb passenger app.
    </td>
  </tr>
  <tr>
    <td valign="top" width="200"><b>Side projects</b><br><sub>along the way<br>Cairo, Florida and Riyadh</sub></td>
    <td valign="top">
      <img src="https://is1-ssl.mzstatic.com/image/thumb/Purple221/v4/d1/9f/40/d19f4064-c4f1-57f9-e024-f140ca16013b/AppIcon-0-0-1x_U007emarketing-0-11-0-85-220.png/96x96bb.jpg" width="28" height="28" align="center" alt="">&nbsp; <a href="https://apps.apple.com/us/app/nutrisha/id1629848188"><b>Nutrisha</b></a><br>Cairo. Nutrition and meal planning, on iOS.<br><br>
      <img src="./.github/assets/app-friends.svg" width="28" height="28" align="center" alt="">&nbsp; <b>Friends</b><br>Florida. A social-connection app for iOS.<br><br>
      <img src="./.github/assets/app-masalekh.svg" width="28" height="28" align="center" alt="">&nbsp; <b>Masalekh Riyadh</b><br>Riyadh. A local-services platform.<br><br>
      <img src="./.github/assets/app-read-on.svg" width="28" height="28" align="center" alt="">&nbsp; <b>Read On Community</b><br>Cairo. An iOS app for a readers' community.<br><br>
      <img src="./.github/assets/app-imc.svg" width="28" height="28" align="center" alt="">&nbsp; <b>IMC Apps</b><br>Internal-process apps for the International Medical Center, on iOS and Android.
    </td>
  </tr>
</table>

<p align="center"><sub><b>4M+</b> downloads at peak (TheCryptoApp), <b>500K+</b> users (Freejna), <b>6,500+</b> buildings (BuildingLink), <b>80+</b> automated flavors, <b>24</b> languages (Pockito), <b>9</b> countries shipped from</sub></p>

## A year in code

<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mohammed-salah-zidane/mohammed-salah-zidane/output/year-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/mohammed-salah-zidane/mohammed-salah-zidane/output/year-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mohammed-salah-zidane/mohammed-salah-zidane/output/year-dark.svg">
  <img width="100%" src="https://raw.githubusercontent.com/mohammed-salah-zidane/mohammed-salah-zidane/output/year-light.svg" alt="The last twelve months on GitHub: a bar for every week, the current and the longest streak, public repositories, stars, followers, and repositories by language.">
</picture>
</p>

<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mohammed-salah-zidane/mohammed-salah-zidane/output/github-contribution-grid-snake-dark.svg">
  <img width="100%" src="https://raw.githubusercontent.com/mohammed-salah-zidane/mohammed-salah-zidane/output/github-contribution-grid-snake.svg" alt="GitHub contribution snake">
</picture>
</p>

<sub>Self-hosted: both pictures are drawn once a day in this repository by [`pictures.yml`](./.github/workflows/pictures.yml) and pushed to the `output` branch.</sub>

## Education, languages, availability

<table>
<tr>
<td width="33%" valign="top">

#### Education

**B.Sc. Computer Science**<br>
Assiut University, Egypt<br>
<sub>2014 to 2018</sub>

</td>
<td width="33%" valign="top">

#### Languages

**Arabic**, native<br>
**English**, fluent<br>
<sub>Working across Egypt, UAE, Saudi Arabia, Ireland, France, Canada, USA.</sub>

</td>
<td width="33%" valign="top">

#### Availability

**Open** to staff and lead iOS roles<br>
Remote-first, global<br>
<sub>Currently Senior iOS Engineer at BuildingLink (NYC, remote).</sub>

</td>
</tr>
</table>

> *The function of good software is to make the complex appear to be simple.*<br>
> Grady Booch

## Get in touch

If you're hiring an iOS lead, want to collaborate on a Swift open-source project, or just want to talk shop about Swift 6 concurrency, Foundation Models or modular SPM architecture, my inbox is open.

- **Email:** [mohamed.zidane95@gmail.com](mailto:mohamed.zidane95@gmail.com)
- **LinkedIn:** [mohamed-salah-zidane](https://www.linkedin.com/in/mohamed-salah-zidane/)
- **GitHub:** [mohammed-salah-zidane](https://github.com/mohammed-salah-zidane)
- **Pockito:** [App Store](https://apps.apple.com/us/app/pockito-ai-expense-tracker/id6755700782) and [Google Play](https://play.google.com/store/apps/details?id=com.pockito)
- **npm:** [PayTabs Ionic Native plugin](https://www.npmjs.com/package/paytabs-ionic-native)
- **Cairo, Egypt.** Open to remote roles worldwide

<p align="center"><sub>Thanks for stopping by. If you read this far, the least I can do is wish you a green-CI kind of day.</sub></p>
