# TapTrench Project Checklist

Use Markdown checkboxes to track work:
- `[ ]` Not done
- `[x]` Implemented and verified
- `~~text~~` Descoped or intentionally not planned

Only mark an item complete after implementation and verification. Keep this
checklist current as the project evolves.

## Current verified baseline

- [x] Phone form submits text, shows feedback, and refreshes history.
- [x] Laptop receives new phone submissions live without reloading.
- [x] Main HTTP routes, basic input validation, history retrieval, and WebSocket
  delivery have automated tests.
- [x] Root Git ignore rules exclude plaintext source for the encrypted-source
  workflow, local database, generated QR code, caches, and development artifacts.

## 1. Security and privacy — required before beta

- [ ] Write down the threat model: same Wi-Fi only, or remote access too?
- [ ] Add secure device pairing and require a token for sending, history, and
  WebSocket access.
- [ ] Restrict allowed origins and validate WebSocket connections.
- [ ] Prevent accidental public-internet exposure; document firewall and
  network requirements.
- [ ] Evaluate HTTPS/TLS for phone-to-laptop communication.
- [ ] Make clipboard copying configurable and explain that it overwrites the
  laptop clipboard.
- [ ] Add controls to clear history and configure retention.
- [ ] Never log submitted text, URLs, pairing tokens, or clipboard contents.
- [ ] Keep credentials, databases, generated files, and local configuration out
  of Git; scan staged files before every public push.
- [ ] Create the encrypted source bundle locally with a strong unique
  passphrase; verify restore before publishing ciphertext.
- [ ] Keep the encryption passphrase out of GitHub and back it up securely.
- [ ] Confirm the public repository contains no plaintext app source or local
  user data.

## 2. Core reliability

- [ ] Handle offline laptops, failed sends, reconnects, and WebSocket disconnects
  gracefully.
- [ ] Test phone success, validation, server-error, and network-offline states.
- [ ] Verify history after page refresh and server restart.
- [ ] Add tests for the 50-item history cap and text-length limit.
- [x] Improve startup, port-conflict, and shutdown behavior on Windows.
- [ ] Test clipboard behavior on every supported operating system.

## 3. Professional UI and accessibility

- [ ] Redesign phone and laptop screens with consistent typography, spacing,
  colors, and components.
- [ ] Add a dark-mode toggle and respect the operating-system theme.
- [ ] Improve mobile usability: touch targets, safe-area spacing, paste support,
  and responsive layout.
- [ ] Add empty-history, loading, disconnected, and error states.
- [ ] Make links readable and clickable while rendering submitted content safely.
- [ ] Support keyboard navigation and screen readers; target WCAG 2.2 AA.
- [ ] Test on current Chrome, Edge, Firefox, and Safari on desktop and mobile.

## 4. Browser extension

- [ ] Build a Chrome/Edge extension using Manifest V3.
- [ ] Add actions to send the current page URL and selected text.
- [ ] Add a context-menu action, popup, and connection status.
- [ ] Use explicit user actions and request only necessary browser permissions.
- [ ] Pair the extension securely with the laptop; do not expose unauthenticated
  send endpoints.
- [ ] Add extension tests and prepare store privacy disclosures before release.
- [ ] Evaluate Firefox support after the first extension release.

## 5. Engineering and release quality

- [x] Add initial automated tests for core HTTP routes, validation, history, and
  WebSocket delivery.
- [ ] Add tests for pairing, authorization failures, rate limits, and other
  security boundaries.
- [ ] Add browser end-to-end tests for phone-to-laptop flows.
- [ ] Set up GitHub Actions for tests, formatting/linting, dependency checks,
  and secret scanning.
- [ ] Document installation, supported platforms, troubleshooting, privacy,
  and data deletion.
- [ ] Establish dependency update and vulnerability-monitoring procedures.
- [ ] Define versioning, release notes, license, support policy, and
  backup/restore behavior.
- [ ] Verify a clean clone can decrypt, install, run, and test the project.

## 6. Later, if users need it

- [ ] Add optional encrypted multi-device sync.
- [ ] Add file transfer with size limits and clear progress/status.
- [ ] Add history search, favorites, and configurable retention.
- [ ] Consider installers and automatic updates.

## Release gate

- [ ] Security and privacy checklist complete.
- [ ] Automated and browser end-to-end suites pass.
- [ ] Public Git review confirms only intended encrypted/source-safe files are
  included.
- [ ] Setup and recovery have been tested from a clean machine.
