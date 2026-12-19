# Auto-Test — ReDown desktop automation / Kit 0.1.21

This independent test kit adapts the original Research Console 0.1.20 (source b42a07e2504204685b17f40f78563e5028f88a4d; original archive SHA-256 958869a719ebf142ac680ce9d0bdb66854e8dd1e5e7d2fbe24773352a7dde672). The reference runtime is byte-for-byte the verified ReDown 0.1.18.43 store package; source commit 5e1b40d98e6bf8aa9643ffc75aac202b43678a59, packaging commit 063b254140023af29f155aba83d45f0e791e4908. No extension code or store repository has been modified by this kit. This repository keeps only the automation machinery, historical fixtures and the current build receipt; the target runtime stays outside this repository. The source donor is Click2Cloud commercial at 4a3b0ba5bd099f66f5a8603ec9261142c8c3ac67. It includes the screenshot-and-more focus, vision, scrolling and viewport fixes, the real-user seeded min/max pacing and GUI controls, and the customer documentation and independent platform vision. The adaptation changes only target selection, the reconciliation safety guard, current-release setup and a bounded Quick 8 Saves preset. The old reconciliation stop on an uncertain delivery is restored.

## Windows setup (Command Prompt)
1. Extract the kit to a new folder, e.g. %USERPROFILE%\Desktop\Auto-Test.
2. In Command Prompt, change to the clone or extracted source folder. Point the kit to the exact extracted release and configure a dedicated test profile and private lab. Use the actual Chrome Downloads directory and disable download prompts in that profile.
   
       set "REDOWN_RUNTIME_DIR=%USERPROFILE%\Desktop\windows\ReDown-0.1.18.43"
       set "REDOWN_LAB=%USERPROFILE%\ReDown-Smoke43-private"
       set "REDOWN_USER_DATA_DIR=%LOCALAPPDATA%\ReDown-Smoke43-Chrome"
       set "REDOWN_DOWNLOADS=%USERPROFILE%\Downloads"
       start "" "%ProgramFiles%\Google\Chrome\Application\chrome.exe" --user-data-dir="%REDOWN_USER_DATA_DIR%" --remote-debugging-port=0 --force-renderer-accessibility

   If Chrome is elsewhere, substitute the actual chrome.exe path. You must have Python 3.10+ with Tcl/Tk; the launcher checks exact kit bytes and installs missing dependencies without a pip cache on its first run. Run `launch.cmd --preflight` to perform these checks without launching the GUI. A root `requirements.txt` forwards to the actual dependency list. Do not expose the local debugging port; close this dedicated Chrome after testing.
3. In that test Chrome, load the already-extracted ReDown 0.1.18.43 at chrome://extensions. Check its version and extension ID ajppphdiamdobknpamcheohmdbdbeoal. Connect authorized TEST cloud accounts (Google, Dropbox, OneDrive) in ReDown and select ready destinations. Set Chrome screenshot shortcut Alt+Q at chrome://extensions/shortcuts. Use provider-default screenshot routing, not imported custom rules. Keep one English Chrome test window visible on the primary display, with the desktop unlocked.
4. In the same Command Prompt, run `launch.cmd`. Click **Quick 8 Saves** in the original GUI, confirm, and leave Chrome alone. The button tests both actions once for each of the four destinations on https://go.dev/blog/gopher. Up to six Free cloud credits may be consumed; no charges or purchases are performed. Disconnected providers are skipped, not counted as verified. F8 stops new work.
5. Export the completed report in the GUI console with `campaigns export latest`. It is also under REDOWN_LAB/image-runs. Keep raw/private reports local; share only redacted summaries. Do not blindly retry unknown delivery; resolve and restore settings first.

## Checkout integrity

Git preserves exact hashed bytes using the root .gitattributes (no automatic newline conversion). On a previously affected checkout, restore tracked files from the updated commit after saving any intentional edits. Do not regenerate hashes locally or disable the checker. `py -3 -B laboratory/agent-native/campaign13/check-kit.py --integrity-only` checks the package without installing dependencies.

## Linux X11 setup
Use a non-default absolute REDOWN_USER_DATA_DIR and a dedicated profile, with desktop accessibility available. For Garuda use:
    
    export REDOWN_RUNTIME_DIR="$HOME/Downloads/ReDown-0.1.18.43"
    export REDOWN_LAB="$HOME/ReDown-Smoke43-private"
    export REDOWN_USER_DATA_DIR="$HOME/ReDown-Smoke43-Chrome"
    export REDOWN_DOWNLOADS="$HOME/Downloads"
    google-chrome --user-data-dir="$REDOWN_USER_DATA_DIR" --remote-debugging-port=0 --force-renderer-accessibility &
    sh launch.sh

Load and connect as above. If your Chrome binary is named differently substitute it. Wayland/managed Chrome can block the physical instrument.

## Exact short command (GUI Research Console or launcher)
    
    run --url https://go.dev/blog/gopher --local --all --count 1 --max-attempts 1 --max-source-failures 1 --max-retries 0 --readiness-timeout 25s --history-timeout 45s --total-seconds 360

Add --preview to plan without effects. The 360-second limit gates new attempts; restoration and in-flight work can extend it. For Windows CLI prefix the command with launch.cmd; on Linux use sh launch.sh. Do not use the historical Start/Full Journey Suite buttons for this smoke test. The older guides and knowledge index describe the donor kit, not current release qualification. Commercial customer documentation is preserved under documentation-for-customers; use this README for the current setup.

## Manual gates not automated by this eight-save test
- Verify one real save in the intended folder for every provider, and check remaining allowance (cloud outputs use credits, local outputs do not).
- Disconnect/reconnect providers one at a time; check account and route readiness. Do not delete actual cloud test data until delivery/reconciliation is settled.
- In a disposable Google test profile check login with AppData permitted and with AppData declined; confirm authorized Google file saves work and expected allowance behavior. Do not delete AppData or reset a real customer's balance.
- Premium activation: use only the authorized Stripe sandbox/test checkout in the appropriate sandbox setup. Never use a live card or real charge for smoke qualification.
- Check privacy/policy and installed visual/keyboard behavior separately.

## Evidence and limitations
Reference runtime SHA-256 matches the 89-file receipt and the exact store ZIP. The quick plan creates 8 planned slots. Twenty-five focused offline planner/runner, recording, target-binding, GUI preset and commercial pacing tests passed. The upstream screenshot-and-more runner had lost the uncertain-save reconciliation guard; this repository restores it. The commercial-derived kit verifies installed bytes via the shelf and preserves its safety/restoration logic. Native Windows GUI input, live provider/API/checkout behavior and actual current-release receipt collection are NOT verified in this workspace. Chrome managed policy previously prevented installing unpacked extensions here. If the physical run reports a mismatch, preserve evidence and stop rather than bypass verification. The donor documentation is retained as README-LEGACY.md and PARITY.md.


## Switch to a later branch or build
The default target is 0.1.18.43. For a compatible new build from screenshot-and-more or a descendant, build and package that extension in its own checkout. Obtain its trusted build-receipt.json and exact unpacked runtime. Do not copy or edit runtime files in Auto-Test. Use absolute paths and explicitly verify the receipt hash against the trusted build. On Windows Command Prompt:

    certutil -hashfile C:\path\to\build-receipt.json SHA256
    set "REDOWN_BUILD_RECEIPT=C:\path\to\build-receipt.json"
    set "REDOWN_BUILD_RECEIPT_SHA256=REPLACE_WITH_TRUSTED_64_HEX_DIGEST"
    set "REDOWN_RUNTIME_DIR=C:\path\to\unpacked"
    launch.cmd run --url https://go.dev/blog/gopher --all --local --count 1 --preview

On Linux use sha256sum and export the three corresponding variables. Restart the GUI after changing targets. The kit binds version from the chosen receipt, checks the extension ID, rejects malformed paths and exact runtime mismatches, and verifies the installed member bytes before physical input. A receipt is not evidence of branch compatibility. The alternative target must retain the Mini settings/recording API, native menus and Alt+Q screenshot binding. Unknown or incompatible targets block instead of bypassing checks. The alternate-version unit case is synthetic; actual builds must be qualified one at a time. Use a separate test profile and lab directory for each target. Only the finite image/screenshot campaign path is qualified offline in this adaptation. The historical rotation, legacy packaging, knowledge regeneration and JS comparison suites remain donor material and are not requalified.

## Verified lineage (Click2Cloud)
- source-acquisition-parity 0a4eee978e377f18e9df90781ce19c835fab7c07 is an ancestor of screenshot-and-more 49f37f38c02ef2da5e3b2225260f7d6c01c9ab5c (27 commits).
- stripe-rdata-integration and chrome-extension-store-submission-full-approval-goal are descendants of screenshot-and-more (38 and 77 commits ahead at inspection). Neither comparison shows a later Python automation-file change. Other descendants real-user, documentation-for-customers and commercial share the newer pacing machinery; the latter adds public-deployment documentation and platform vision.
- These ancestry observations do not establish installed compatibility. Default target is the separately promoted store release 0.1.18.43.

Optional visual discovery uses local OpenCV + NumPy if installed; the donor falls back to DOM discovery on vision failure. No source is sent to a vision service. No live accounts, passwords, credentials, private Chrome profiles, raw recordings, receipts containing customer data, outputs or test reports from real accounts belong in Git.


## Commercial documentation and pacing
- [CLI and customer guide](documentation-for-customers/README.md) (historical donor setup; use the setup above for the current release).
- [Real-user timing](documentation-for-customers/05-REAL-USER-SIMULATION.md): explicit min/max delay pair and seed, including zero/fixed ranges. E.g. append `--min-delay 0.2 --max-delay 0.6 --seed 13` to a finite plan and preview. The Quick 8 Saves preset deliberately does not inherit longer GUI pacing.
- [Independent platform vision](vision/INDEPENDENT-AUTOMATION-PLATFORM.md) and [public deployment checklist](milestones/PUBLIC-DEPLOYMENT-CHECKLIST.md): future goals and open acceptance items, not claims of completed general-purpose capability.
- [Focused offline evidence](OFFLINE-TESTS.txt) and [8-slot preview](SMOKE-PREVIEW.json). Live Chrome, cloud provider and full legacy research suite tests remain outstanding. No release/store submission or billing was performed.
